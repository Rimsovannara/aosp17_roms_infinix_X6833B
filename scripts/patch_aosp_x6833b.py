#!/usr/bin/env python3
"""Android 17 AOSP (Evolution X 12.4 / crDroid 13.1) -> Infinix Note 30 (X6833B) Patcher.

Operates directly on a mounted rw EXT4 Treble AOSP system root (/mnt/aosp_sys):
  1. Patches 64-bit & 32-bit libutils.so (Android 17 epoll_pwait2 -> epoll_pwait for Linux 5.10.209!).
  2. Patches libsurfaceflinger.so (HWC 2.3 getDisplayConnectionType).
  3. Applies Linux 5.10 BPF / apexd non-blocking init shims & installs init.x6833b_aosp.rc
     with exact root:root 0644 + u:object_r:system_file:s0 SELinux label.
  4. Registers VNDK 31 in system/system_ext/etc/vintf/manifest.xml if missing.
  5. Compiles & installs signed X6833BFrameworkResOverlay.apk (12-bit IPS LCD backlight + auto-brightness)
     into system/product/overlay/ with root:root 0644 + u:object_r:system_file:s0 SELinux label.
  6. Patches system/build.prop & system/product/etc/build.prop with X6833B hardware + Champion Helio G99
     120Hz properties while preserving every existing file's SELinux xattr.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patch_libutils_epoll import patch_libutils
from patch_surfaceflinger_hwc import patch_surfaceflinger


def log(msg: str) -> None:
    print(f"[patch_aosp_x6833b] {msg}", flush=True)


def set_selinux_and_perms(path: Path, ctx: str = "u:object_r:system_file:s0", mode: int = 0o644) -> None:
    try:
        if hasattr(os, "chown") and os.geteuid() == 0:
            os.chown(path, 0, 0)
    except OSError:
        pass
    try:
        os.chmod(path, mode)
    except OSError:
        pass
    if hasattr(os, "setxattr"):
        try:
            os.setxattr(path, "security.selinux", ctx.encode("utf-8") + b"\x00", follow_symlinks=False)
        except OSError as exc:
            log(f"WARN: could not set security.selinux on {path}: {exc}")


def read_text_preserve_ctx(path: Path) -> tuple[str, bytes | None]:
    ctx = None
    if hasattr(os, "getxattr") and path.exists():
        try:
            ctx = os.getxattr(path, "security.selinux", follow_symlinks=False)
        except OSError:
            pass
    return path.read_text(encoding="utf-8", errors="replace"), ctx


def write_text_preserve_ctx(path: Path, text: str, ctx: bytes | None) -> None:
    path.write_text(text, encoding="utf-8")
    if ctx is not None and hasattr(os, "setxattr"):
        try:
            os.setxattr(path, "security.selinux", ctx, follow_symlinks=False)
        except OSError:
            pass


def set_props(prop_path: Path, updates: dict[str, str]) -> int:
    if not prop_path.exists():
        return 0
    raw, ctx = read_text_preserve_ctx(prop_path)
    lines = raw.splitlines()
    seen = set()
    out = []
    for line in lines:
        m = re.match(r"^\s*([^#=\s]+)\s*=", line)
        if m and m.group(1) in updates:
            k = m.group(1)
            out.append(f"{k}={updates[k]}")
            seen.add(k)
        else:
            out.append(line)
    missing = [f"{k}={v}" for k, v in updates.items() if k not in seen]
    if missing:
        out.append("")
        out.append("# Added by Infinix Note 30 (X6833B) AOSP 17 port patcher")
        out.extend(missing)
    write_text_preserve_ctx(prop_path, "\n".join(out) + "\n", ctx)
    return len(updates)


def patch_props(sys_root: Path, stats: dict, *, performance_build: bool = True) -> None:
    sys_prop = sys_root / "system" / "build.prop"
    prod_prop = sys_root / "system" / "product" / "etc" / "build.prop"

    updates = {
        "ro.sf.lcd_density": "460",
        "ro.adb.secure": "0",
        "ro.debuggable": "0" if performance_build else "1",
        "persist.sys.usb.config": "mtp,adb",
        "ro.control_privapp_permissions": "log",
        "ro.vndk.version": "31",
        "ro.product.vndk.version": "31",
        "ro.vendor.transsion.backlight_hal.optimization": "1",
        # X6833B NXP SN1xx/SN2xx HIDL 1.2 NFC HAL does not answer NCI_ANDROID_GET_CAPS (2F 0C 01 00);
        # prevents nfc_ncif_cmd_timeout() SIGABRT loop on Android 16 QPR2 NfcNciApex
        "ro.nfc.get_caps_supported": "false",
        "ro.nfc.observe_mode_supported": "false",
        # Mali-G57 MC2 native Skia Vulkan HWUI + SkiaGL RenderEngine; disable full-screen GPU window blur
        # (prevents forceClientComposition=true / 106% SurfaceFlinger CPU on Mali-G57 MC2, keeping pure HWC DEVICE composition)
        "ro.hwui.use_vulkan": "true",
        "debug.hwui.renderer": "skiavk",
        "debug.renderengine.backend": "skiagl",
        "debug.renderengine.blur_algorithm": "kawase",
        "ro.sf.blurs_are_expensive": "1",
        "ro.surface_flinger.supports_background_blur": "0",
        "persist.sys.sf.disable_blurs": "1",
        # True 120Hz (8.33ms period) SurfaceFlinger pacing + 2ms HWC min duration (eliminates 3-frame input latency & HWC misses)
        "vendor.debug.sf.hwc.min.duration": "2000000",
        "debug.sf.high_fps.hwc.min.duration": "2000000",
        "debug.sf.hwc.min.duration": "2000000",
        "debug.sf.late.app.duration": "6800000",
        "debug.sf.late.sf.duration": "5000000",
        "debug.sf.early.app.duration": "7300000",
        "debug.sf.early.sf.duration": "6000000",
        "debug.sf.earlyGl.app.duration": "7300000",
        "debug.sf.earlyGl.sf.duration": "7000000",
        "debug.sf.high_fps.early.app.duration": "7300000",
        "debug.sf.high_fps.early.sf.duration": "6000000",
        "debug.sf.high_fps.earlyGl.app.duration": "7300000",
        "debug.sf.high_fps.earlyGl.sf.duration": "7000000",
        "debug.sf.high_fps.late.app.duration": "6800000",
        "debug.sf.high_fps.late.sf.duration": "5000000",
        "debug.sf.default_idle_timer_ms": "3000",
        "debug.sf.set_idle_timer_ms": "3000",
        "debug.sf.disable_backpressure": "0",
        "debug.sf.enable_gl_backpressure": "1",
        "debug.hwui.initialize_gl_always": "1",
        "ro.surface_flinger.max_frame_buffer_acquired_buffers": "4",
        "ro.surface_flinger.has_wide_color_display": "false",
        "ro.surface_flinger.enable_frame_rate_override": "false",
        "ro.surface_flinger.use_content_detection_for_refresh_rate": "false",
        "ro.surface_flinger.uclamp.min": "350",
        "ro.surface_flinger.set_touch_timer_ms": "3000",
        "ro.surface_flinger.set_idle_timer_ms": "3000",
        "ro.surface_flinger.game_default_frame_rate_override": "120",
        "vendor.debug.sf.cpupolicy": "0",
        # LMK PSI responsiveness
        "ro.lmk.psi_complete_stall_ms": "50",
        "ro.lmk.psi_partial_stall_ms": "70",
        "ro.lmk.thrashing_limit": "30",
        "ro.lmk.thrashing_limit_decay": "2",
        "ro.lmk.swap_free_low_percentage": "30",
        "ro.lmk.swap_compression_ratio": "3",
        # USAP pool + LITTLE-core dex2oat
        "dalvik.vm.usap_pool_enabled": "true",
        "dalvik.vm.usap_pool_size_max": "3",
        "dalvik.vm.usap_pool_size_min": "1",
        "dalvik.vm.usap_refill_threshold": "1",
        "persist.device_config.runtime_native.usap_pool_enabled": "true",
        "dalvik.vm.dex2oat-threads": "4",
        "dalvik.vm.background-dex2oat-threads": "2",
        "dalvik.vm.boot-dex2oat-threads": "4",
        "dalvik.vm.dex2oat-cpu-set": "0,1,2,3,4,5",
        "dalvik.vm.background-dex2oat-cpu-set": "0,1,2,3",
        "persist.dalvik.vm.dex2oat-threads": "4",
        "persist.vendor.mdlog.need_dump": "0",
        "persist.vendor.MB.wifisalog": "0",
        "persist.debug.perfetto.persistent_sysui_tracing_for_bugreport": "0",
        "persist.traced.enable": "0",
        "persist.debug.dalvik.vm.jdwp.enabled": "0",
    }

    patched_files = []
    if sys_prop.exists():
        set_props(sys_prop, updates)
        patched_files.append("system/build.prop")
    if prod_prop.exists():
        set_props(prod_prop, updates)
        patched_files.append("system/product/etc/build.prop")
    stats["patched_build_props"] = patched_files
    stats["build_profile"] = "performance" if performance_build else "debug"
    log(f"Patched build.props: {patched_files}")


def patch_kernel510_init_shims(sys_root: Path, repo_dir: Path, stats: dict) -> None:
    rc_dirs = [
        sys_root / "system" / "etc" / "init",
        sys_root / "system" / "system_ext" / "etc" / "init",
    ]
    patched_rcs: list[str] = []
    for d in rc_dirs:
        if not d.exists():
            continue
        for rc in sorted(d.glob("*.rc")):
            if "bpf" not in rc.name.lower() and rc.name != "apexd.rc":
                continue
            txt, ctx = read_text_preserve_ctx(rc)
            orig = txt
            txt = re.sub(r"^\s*reboot_on_failure\b.*$", "    # [X6833B-5.10] disabled reboot_on_failure", txt, flags=re.M)
            if "bpf" in rc.name.lower():
                txt = re.sub(r"^\s*critical\b.*$", "    # [X6833B-5.10] disabled critical", txt, flags=re.M)
                txt = re.sub(
                    r"^(\s*)wait_for_prop\s+bpf\.progs_loaded\s+1\s*$",
                    r"\1# [X6833B-5.10] non-blocking fallback on Linux 5.10\n\1setprop bpf.progs_loaded 1",
                    txt,
                    flags=re.M,
                )
            if txt != orig:
                write_text_preserve_ctx(rc, txt, ctx)
                patched_rcs.append(rc.relative_to(sys_root).as_posix())

    init_dir = sys_root / "system" / "etc" / "init"
    rc_src = repo_dir / "patches" / "init.x6833b_aosp.rc"
    if rc_src.exists() and init_dir.exists():
        dst = init_dir / "init.x6833b_aosp.rc"
        shutil.copy2(rc_src, dst)
        set_selinux_and_perms(dst, "u:object_r:system_file:s0", 0o644)
        patched_rcs.append("system/etc/init/init.x6833b_aosp.rc(added)")

    log(f"Applied Linux 5.10 init shims: {patched_rcs}")
    stats["patched_init_rcs"] = patched_rcs


def patch_vintf_vndk31(sys_root: Path, stats: dict) -> None:
    for rel in ("system/system_ext/etc/vintf/manifest.xml", "system/etc/vintf/manifest.xml"):
        manifest = sys_root / rel
        if manifest.exists():
            txt, ctx = read_text_preserve_ctx(manifest)
            if "<version>31</version>" not in txt and "</manifest>" in txt:
                block = "    <vendor-ndk>\n        <version>31</version>\n    </vendor-ndk>\n</manifest>"
                write_text_preserve_ctx(manifest, txt.replace("</manifest>", block, 1), ctx)
                log(f"Added VNDK 31 to {rel}")
                stats["vintf_vndk31_added"] = rel
                return


def patch_libutils_for_kernel510(sys_root: Path, stats: dict) -> None:
    patched: list[str] = []
    lib64 = sys_root / "system" / "lib64" / "libutils.so"
    lib32 = sys_root / "system" / "lib" / "libutils.so"
    if not lib64.exists():
        raise FileNotFoundError(f"Expected 64-bit libutils.so not found: {lib64}")

    ctx64 = None
    if hasattr(os, "getxattr"):
        try:
            ctx64 = os.getxattr(lib64, "security.selinux", follow_symlinks=False)
        except OSError:
            pass
    if patch_libutils(lib64):
        if ctx64 and hasattr(os, "setxattr"):
            try:
                os.setxattr(lib64, "security.selinux", ctx64, follow_symlinks=False)
            except OSError:
                pass
        patched.append("system/lib64/libutils.so")
    elif b"epoll_pwait2" in lib64.read_bytes():
        raise RuntimeError(f"64-bit {lib64} imports epoll_pwait2 but lacks pollOnceNs!")
    else:
        log("INFO: 64-bit libutils.so does not use epoll_pwait2")

    if lib32.exists():
        ctx32 = None
        if hasattr(os, "getxattr"):
            try:
                ctx32 = os.getxattr(lib32, "security.selinux", follow_symlinks=False)
            except OSError:
                pass
        if patch_libutils(lib32):
            if ctx32 and hasattr(os, "setxattr"):
                try:
                    os.setxattr(lib32, "security.selinux", ctx32, follow_symlinks=False)
                except OSError:
                    pass
            patched.append("system/lib/libutils.so")
    log(f"libutils.so patch result: {patched}")
    stats["libutils_patched"] = patched


def patch_surfaceflinger_for_hwc23(sys_root: Path, stats: dict) -> None:
    candidates = [
        sys_root / "system" / "lib64" / "libsurfaceflinger.so",
        sys_root / "system" / "system_ext" / "lib64" / "libsurfaceflinger.so",
    ]
    sf_lib = next((p for p in candidates if p.exists()), None)
    if sf_lib is None:
        log("WARN: libsurfaceflinger.so not found; skipping HWC 2.3 patch")
        stats["surfaceflinger_patched"] = None
        return
    ctx = None
    if hasattr(os, "getxattr"):
        try:
            ctx = os.getxattr(sf_lib, "security.selinux", follow_symlinks=False)
        except OSError:
            pass
    if patch_surfaceflinger(sf_lib):
        if ctx and hasattr(os, "setxattr"):
            try:
                os.setxattr(sf_lib, "security.selinux", ctx, follow_symlinks=False)
            except OSError:
                pass
        rel = sf_lib.relative_to(sys_root).as_posix()
        log(f"Patched {rel} for HWC 2.3 getDisplayConnectionType")
        stats["surfaceflinger_patched"] = rel
    else:
        log(f"INFO: HidlComposer::getDisplayConnectionType not present in {sf_lib}; skipped")
        stats["surfaceflinger_patched"] = "not_needed"


def install_x6833b_overlays(sys_root: Path, repo_dir: Path, build_tools_dir: Path | None, stats: dict) -> None:
    overlays_dir = repo_dir / "overlays"
    framework_res = sys_root / "system" / "framework" / "framework-res.apk"
    out_dir = sys_root / "system" / "product" / "overlay"
    if not framework_res.exists():
        raise FileNotFoundError(f"framework-res.apk not found: {framework_res}")
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable,
        str(repo_dir / "scripts" / "build_overlays.py"),
        "--overlays-dir", str(overlays_dir),
        "--framework-res", str(framework_res),
        "--out-dir", str(out_dir),
    ]
    if build_tools_dir:
        cmd.extend(["--tools-dir", str(build_tools_dir)])
    subprocess.run(cmd, check=True)
    apk = out_dir / "X6833BFrameworkResOverlay.apk"
    if not apk.exists():
        raise RuntimeError(f"Expected overlay missing: {apk}")
    set_selinux_and_perms(apk, "u:object_r:system_file:s0", 0o644)
    log(f"Installed signed X6833B overlay: {apk}")
    stats["x6833b_overlays"] = [apk.name]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sys-root", required=True, type=Path)
    ap.add_argument("--repo-dir", required=True, type=Path)
    ap.add_argument("--build-tools-dir", type=Path, default=None)
    ap.add_argument("--rom-name", required=True)
    ap.add_argument("--report-out", required=True, type=Path)
    ap.add_argument("--performance-build", action="store_true")
    args = ap.parse_args()

    stats: dict = {"target": "Infinix-X6833B", "rom": args.rom_name}
    patch_props(args.sys_root, stats, performance_build=args.performance_build)
    patch_kernel510_init_shims(args.sys_root, args.repo_dir, stats)
    patch_vintf_vndk31(args.sys_root, stats)
    patch_libutils_for_kernel510(args.sys_root, stats)
    patch_surfaceflinger_for_hwc23(args.sys_root, stats)
    install_x6833b_overlays(args.sys_root, args.repo_dir, args.build_tools_dir, stats)

    args.report_out.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    log(f"AOSP 17 X6833B patch completed cleanly -> {args.report_out}")


if __name__ == "__main__":
    main()
