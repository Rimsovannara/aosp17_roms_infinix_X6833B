# Android 17 AOSP ROMs (Evolution X 12.4 & crDroid 13.1) for Infinix Note 30 (`X6833B`)

Automated GitHub Actions pipeline that patches and packages the latest **Android 17** AOSP custom ROMs — **Evolution X 12.4 GAPPS** and **crDroid 13.1 GAPPS** — into **1-click recovery-flashable dynamic-partition ZIPs** pre-configured for the **Infinix Note 30 (`X6833B`, MediaTek Helio G99 `MT6789`)**.

> **1-Click Single Flashable ZIPs (SourceForge Global Mirrors):**
> [Download from SourceForge (`AOSP-Android17/`)](https://sourceforge.net/projects/hyperos4-infinix-x6833b/files/AOSP-Android17/)

> **Status:** Automated CI builds with EXT4 `e2fsck -fn` integrity checks, preserved SELinux xattrs, binary Linux `5.10` patches, and super partition budget validation. Hardware testing on `X6833B` is recommended after backing up your data. Does **not** include root (preserves any existing KernelSU-Next / Magisk on `boot`).

---

## Included Android 17 ROMs

| ROM | Version | Android | Built-in GApps | Source |
| --- | --- | --- | --- | --- |
| **Evolution X** | `12.4` (`2026-12-01`) | **Android 17** | Yes (GAPPS) | `Doze-off/EvoX_treble` |
| **crDroid** | `13.1` (`2026-12-02`) | **Android 17** | Yes (GAPPS) | `Doze-off/crdroid_gsi_treble` |

---

## X6833B Patches Baked Into Every ZIP

- **Android 17 on Linux `5.10` Binary & Init Fixes**:
  - Binary-patched 64-bit & 32-bit `libutils.so` (`epoll_pwait2` → `epoll_pwait` trampoline).
  - HWC 2.3 `libsurfaceflinger.so` binary patch (`HidlComposer::getDisplayConnectionType`).
  - Linux `5.10` BPF / `apexd` non-blocking init shims + `VNDK 31` VINTF check.
- **X6833B Display & Backlight**:
  - Signed `X6833BFrameworkResOverlay.apk` (12-bit IPS LCD backlight + exact X6833B auto-brightness curve + OLED AOD disabled) + `ro.vendor.transsion.backlight_hal.optimization=1` + `460` DPI.
- **Champion 120 Hz Helio G99 Smoothness Stack**:
  - Native **Skia Vulkan HWUI** (`ro.hwui.use_vulkan=true`, `debug.hwui.renderer=skiavk`) + `SkiaGL` RenderEngine with single-pass **`Kawase` blur**.
  - Tuned 120 Hz SurfaceFlinger (`2 ms` HWC min, `11.1 / 13.8–16.6 ms` durations, `acquired_buffers=4`, `has_wide_color_display=false`, `vendor.debug.sf.cpupolicy=0`).
  - Mali-G57 MC2 GED fast GPU DVFS, MediaTek FPSGO 120 Hz rescue (`thrm_temp_th=75°C`), `6 ms` CFS preemption, EAS `uclamp` (`display=35%`, `foreground=15%`, `rt=360`), lockless UFS `none`, USAP Zygote pool, and LITTLE-core `dex2oat` isolation.
- **1-Click Dynamic-Partition Recovery Installer**:
  - Automatically resizes `product` and `system_ext` to `0` bytes (so Treble AOSP's internal `/product → /system/product` and `/system_ext → /system/system_ext` work cleanly), resizes `system` to exact image size, stream-flashes `system.img.gz`, and backs up + disables `vbmeta` AVB flags.

---

## Flashing Instructions

1. Download the single `.zip` for **Evolution X 12.4** or **crDroid 13.1** from [SourceForge (`AOSP-Android17/`)](https://sourceforge.net/projects/hyperos4-infinix-x6833b/files/AOSP-Android17/) (or GitHub Releases).
2. Boot into **OrangeFox, TWRP, PBRP, or SHRP** recovery.
3. Flash the ZIP directly.
4. **First install / switching ROMs:** go to **Wipe → Format Data** → type `yes`.
5. Tap **Reboot → System**.

### Safety Guarantees

- **ONLY** resizes `product`/`system_ext` (to `0`) and flashes `system` on the active slot.
- **NEVER** modifies `vendor`, `vendor_dlkm`, `odm_dlkm`, `boot` (root preserved), `vendor_boot` (recovery preserved), `proinfo`, or `nvram`.
- Automatically backs up `vbmeta` to `/sdcard/Download/vbmeta<slot>_backup_before_aosp17.img` before disabling AVB flags.
