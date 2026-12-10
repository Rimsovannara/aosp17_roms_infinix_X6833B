import tempfile
import unittest
from pathlib import Path
import sys

REPO_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_DIR / "scripts"))
import patch_aosp_x6833b as patcher


class Aosp17PatcherTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.sys_root = Path(self.tmp.name)
        (self.sys_root / "system" / "etc" / "init").mkdir(parents=True)
        (self.sys_root / "system" / "product" / "etc").mkdir(parents=True)
        (self.sys_root / "system" / "system_ext" / "etc" / "vintf").mkdir(parents=True)
        (self.sys_root / "system" / "build.prop").write_text("ro.sf.lcd_density=420\n", encoding="utf-8")
        (self.sys_root / "system" / "product" / "etc" / "build.prop").write_text("ro.debuggable=1\n", encoding="utf-8")
        (self.sys_root / "system" / "system_ext" / "etc" / "vintf" / "manifest.xml").write_text(
            '<manifest version="1.0" type="framework">\n</manifest>\n', encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_props_vintf_and_init_shims(self) -> None:
        stats: dict = {}
        (self.sys_root / "system" / "etc" / "init" / "bpfloader.rc").write_text(
            "service bpfloader /system/bin/bpfloader\n    critical\n    reboot_on_failure reboot\n    wait_for_prop bpf.progs_loaded 1\n",
            encoding="utf-8",
        )
        patcher.patch_props(self.sys_root, stats, performance_build=True)
        patcher.patch_kernel510_init_shims(self.sys_root, REPO_DIR, stats)
        patcher.patch_vintf_vndk31(self.sys_root, stats)

        sys_txt = (self.sys_root / "system" / "build.prop").read_text(encoding="utf-8")
        prod_txt = (self.sys_root / "system" / "product" / "etc" / "build.prop").read_text(encoding="utf-8")
        for txt in (sys_txt, prod_txt):
            self.assertIn("ro.sf.lcd_density=460", txt)
            self.assertIn("ro.hwui.use_vulkan=true", txt)
            self.assertIn("debug.hwui.renderer=skiavk", txt)
            self.assertIn("debug.renderengine.blur_algorithm=kawase", txt)
            self.assertIn("ro.debuggable=0", txt)
            self.assertIn("ro.nfc.get_caps_supported=false", txt)
            self.assertIn("ro.nfc.observe_mode_supported=false", txt)
            self.assertIn("ro.surface_flinger.supports_background_blur=0", txt)
            self.assertIn("debug.sf.late.sf.duration=5000000", txt)

        self.assertTrue((self.sys_root / "system" / "etc" / "init" / "init.x6833b_aosp.rc").exists())
        bpf_txt = (self.sys_root / "system" / "etc" / "init" / "bpfloader.rc").read_text()
        self.assertIn("setprop bpf.progs_loaded 1", bpf_txt)
        self.assertIn("<version>31</version>", (self.sys_root / "system" / "system_ext" / "etc" / "vintf" / "manifest.xml").read_text())

        rc_bytes = (REPO_DIR / "patches" / "init.x6833b_aosp.rc").read_bytes()
        self.assertNotIn(b"\r\n", rc_bytes)
        self.assertIn(b"write /sys/block/sda/queue/scheduler none", rc_bytes)
        self.assertNotIn(b"latch_unsignaled 1", rc_bytes)


if __name__ == "__main__":
    unittest.main()
