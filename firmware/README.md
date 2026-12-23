# Firmware

Lisensi GPL-3.0. File biner di sini dibangun dari sumber berikut ditambah file di folder ini.

| Firmware | Sumber | Commit |
|---|---|---|
| ArduPlane 4.8.0-dev | https://github.com/ArduPilot/ardupilot | `63c16386f7d1f71a67668349720e544e915626ff` |
| INAV 9.1.0 | https://github.com/iNavFlight/inav | `e519b69b02e27c8bdc03b4a0889f1baaae211a54` |

* ArduPilot: tambahkan `ardupilot/FarhanF405` ke `libraries/AP_HAL_ChibiOS/hwdef/`.
* INAV: tambahkan `inav/target_source/FARHANF405` ke `src/main/target/`, lalu terapkan `inav/sdio_pullup.patch`.

Cara flash dan kompilasi ada di [panduan](../docs/PANDUAN.md). Untuk ArduPilot, versi ini adalah versi pengembangan.
