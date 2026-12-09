# Evolution X 12.4 & crDroid 13.1 (Android 17 GAPPS) for Infinix Note 30 (`X6833B`)

[![Download Evolution X](https://img.shields.io/badge/Download-Evolution%20X%2012.4%20(1.96%20GiB)-1d4ed8?style=for-the-badge&logo=sourceforge&logoColor=white)](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/EvolutionX-12.4-GAPPS-A17-12.4-20261201-X6833B-r3.zip/download)
[![Download crDroid](https://img.shields.io/badge/Download-crDroid%2013.1%20(1.64%20GiB)-0f766e?style=for-the-badge&logo=sourceforge&logoColor=white)](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/crDroid-13.1-GAPPS-A17-13.1-20261202-X6833B-r3.zip/download)
[![Android 17](https://img.shields.io/badge/Android-17%20GAPPS-3DDC84?style=for-the-badge&logo=android&logoColor=white)](#what-works-live-verified-on-x6833b)
[![No Root](https://img.shields.io/badge/Root-Not%20Included-blue?style=for-the-badge)](#safety-guarantees)

Fast, clean, **live-verified Android 17 GAPPS** custom ROMs adapted specifically for the **Infinix Note 30 (`X6833B`, Helio G99 `MT6789`)** with Linux `5.10` binary fixes, 12-bit IPS LCD backlight curve, and the Helio G99 Champion `120 Hz` stack baked in.

---

## Easy 1-Click Downloads (Latest `r3`)

> **New to flashing?** Just pick **one** ROM below and click its direct SourceForge link — single flashable ZIP, Google Play Store included, no extra GApps ZIP needed!

| ROM | Size | First Boot | Direct Single-ZIP Download | SHA-256 |
| :--- | :---: | :---: | :--- | :--- |
| **Evolution X 12.4 GAPPS** | `1.96 GiB` | `77.1 s` | [**Download Evolution X 12.4 (`r3`)**](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/EvolutionX-12.4-GAPPS-A17-12.4-20261201-X6833B-r3.zip/download) · [GitHub](https://github.com/Rimsovannara/aosp17_roms_infinix_X6833B/releases/tag/evox-12.4-r3) | `5b8dd50a9c3b482effa3282e7409ee4eb6ccc489e8990d3824e148f81d3ccae8` |
| **crDroid 13.1 GAPPS** | `1.64 GiB` | `56.5 s` | [**Download crDroid 13.1 (`r3`)**](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/crDroid-13.1-GAPPS-A17-13.1-20261202-X6833B-r3.zip/download) · [GitHub](https://github.com/Rimsovannara/aosp17_roms_infinix_X6833B/releases/tag/crdroid-13.1-r3) | `009c74cc30289f63a33df492cfb6a2ad34a7a38701cfcabf06ffd05227936b69` |

---

## Beginner Step-by-Step Install Guide

### What You Need First
- **Infinix Note 30 (`X6833B`)** with an unlocked bootloader and stock **Android 14 (`240703V808`)** base.
- A custom recovery installed: [OrangeFox R12.0 A14](https://github.com/Rimsovannara/ofox_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [TWRP A14](https://github.com/Rimsovannara/recovery_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [PBRP A14](https://github.com/Rimsovannara/pbrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [SHRP A14](https://github.com/Rimsovannara/shrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [Lineage Recovery A14](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- Back up your personal files before starting.

### 4 Simple Steps
1. **Download** either **Evolution X 12.4** or **crDroid 13.1** using the single-ZIP link above.
2. **Boot into Recovery** (OrangeFox / TWRP / PBRP / SHRP) and **Install / Flash** the ZIP directly.
3. **First Install / Switching ROMs:** Tap **Wipe → Format Data** → type `yes` and confirm.
4. Tap **Reboot → System** (~1 minute first boot!).

---

## What Works (Live-Verified on `X6833B`)

- **Boot & Stability:** `56.5 s` (crDroid 13.1) / `77.1 s` (Evolution X 12.4), **`0` crashes / `0` ANRs**.
- **Display & Backlight:** `1080×2460 @ 120 / 90 / 60 Hz`, `460 DPI`, pitch-black screen off (`BL=0`), full `0–4095` 12-bit IPS LCD brightness & auto-brightness via signed `X6833BFrameworkResOverlay.apk`.
- **Full Hardware:** Dual-SIM 4G LTE RIL/Baseband, Wi-Fi, Bluetooth, 2 Cameras, Side Fingerprint (`0` HAL deaths), Audio, Google Play Store / GMS, and USB MTP/ADB.
- **Performance:** Mali-G57 Skia Vulkan HWUI (`skiavk`), single-pass Kawase blur, Helio G99 Champion `120 Hz` SurfaceFlinger / GED / FPSGO / EAS `uclamp` / lockless UFS tuning.

---

## Safety Guarantees

- Does **not** include root (preserves any existing KernelSU-Next / Magisk on `boot`).
- **ONLY** modifies dynamic `system` / `product` / `system_ext` on the active slot — **never touches** `vendor`, `vendor_dlkm`, `odm_dlkm`, `boot`, `vendor_boot`, `proinfo`, or `nvram`.
- Automatically backs up `vbmeta` to `/sdcard/Download/` before disabling AVB flags.
---

## All Infinix Note 30 (`X6833B`) ROMs & Recoveries Hub

Looking for another ROM for **Infinix Note 30 (`X6833B`)**? All single flashable ZIPs are hosted on [SourceForge (`infinix-x6833b-roms`)](https://sourceforge.net/projects/infinix-x6833b-roms/files/):

| ROM | Android | Latest | Status on `X6833B` | Direct Download |
| :--- | :---: | :---: | :--- | :--- |
| [**OxygenOS 15 Global**](https://github.com/Rimsovannara/oxygenos15_port_infinix_X6833B) | 15 | `r10` | Live-verified (`57s` boot, full HW, instant Power key & LCD) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/OxygenOS-15/OxygenOS15-CPH2605_15.0.0.2000_EX01-X6833B-Port-r10.zip/download) |
| [**HyperOS 4 China**](https://github.com/Rimsovannara/hyperos4_port_infinix_X6833B) | 17 | `r8` | Live-verified (locked `120 Hz`, Liquid Glass, full HW) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS4-China/HyperOS4-OS4.0.4.0.XOJCNXM-X6833B-Experimental-Port-r8.zip/download) |
| [**HyperOS 3 Global**](https://github.com/Rimsovannara/hyperos3_global_port_infinix_X6833B) | 16 | `r3` | Live-verified (`141s` boot, Global GMS, full HW) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/HyperOS3-Global/HyperOS3-Global-OS3.0.308.0.WNFMIXM-X6833B-Port-r3.zip/download) |
| [**Evolution X 12.4 GAPPS**](https://github.com/Rimsovannara/aosp17_roms_infinix_X6833B) | 17 | `r3` | Live-verified (`77s` boot, full HW, `0` crashes) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/EvolutionX-12.4-GAPPS-A17-12.4-20261201-X6833B-r3.zip/download) |
| [**crDroid 13.1 GAPPS**](https://github.com/Rimsovannara/aosp17_roms_infinix_X6833B) | 17 | `r3` | Live-verified (`56s` boot, full HW, `0` crashes) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/AOSP-Android17/crDroid-13.1-GAPPS-A17-13.1-20261202-X6833B-r3.zip/download) |
| [**Nothing OS 5.0 Global**](https://github.com/Rimsovannara/nothingos5_port_infinix_X6833B) | 17 | `r6` | Beta (`153s` boot, Wi-Fi/BT/Cam/FP OK; **no SIM RIL**) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/NothingOS-5.0/NothingOS5-C5.0-261112-1938-X6833B-Port-r6.zip/download) |
| [**Pyongyang 2407 Modernized**](https://github.com/Rimsovannara/pyongyang2407_port_infinix_X6833B) | 17 | `r2` | Live-verified (`51s` boot, crDroid 13.1 + 2407 media pack) | [SourceForge Single ZIP](https://sourceforge.net/projects/infinix-x6833b-roms/files/Pyongyang-2407/Pyongyang2407-Modernized-A17-X6833B-r2.zip/download) |

**Compatible Android 14 Recoveries:** [OrangeFox R12.0 A14](https://github.com/Rimsovannara/ofox_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [TWRP A14](https://github.com/Rimsovannara/recovery_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [PBRP A14](https://github.com/Rimsovannara/pbrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [SHRP A14](https://github.com/Rimsovannara/shrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808) · [Lineage Recovery A14](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
