# FarhanF405-FC

Flight controller STM32F405 modular, dirancang untuk pesawat fixed wing dan bisa memakai semua firmware kendaraan ArduPilot. Semua komponennya modul jadi dan komponen berkaki, jadi bisa disolder tangan tanpa SMD. Pinout mengikuti Matek F405-WING dengan penyesuaian untuk slot microSD bawaan dev board.

*Hand-solderable, module-based STM32F405 flight controller for fixed wing aircraft. KiCad PCBs, INAV and ArduPilot firmware, and a 3D printable case.*

> [!WARNING]
> **Status: prototipe, belum pernah dirakit atau diterbangkan.** Desain lolos pemeriksaan aturan PCB dan firmware berhasil dikompilasi, tetapi belum ada uji fisik. Baca [panduan](docs/PANDUAN.md) sebelum memesan PCB.

![Tampilan 3D di KiCad](docs/images/tampilan_3d_kicad.png)

## Spesifikasi

| | |
|---|---|
| MCU | STM32F405RGT6, WeAct Core Board, bisa dicopot pasang |
| IMU | BMI160 (SPI) |
| Barometer | BMP280 (I2C) |
| Kompas | GY-271, QMC5883L atau HMC5883L (I2C) |
| Log | microSD lewat SDIO 4 bit |
| Output | 10 PWM di pin header lurus |
| UART | 5 (RC, GPS, TELEM, UART4, UART6) |
| I2C | 2 soket JST XH |
| Baterai | 2S sampai 4S, sensor tegangan |
| Jalur daya | Dirancang untuk 40 A dengan tembaga 2 oz, belum diuji |
| BEC | MP1584EN 5 V, digabung dengan BEC ESC lewat dioda |
| Ukuran | PCB 49 x 59,2 mm, case 53,4 x 63,6 x 37,8 mm |
| Firmware | ArduPilot 4.7.3 (Plane, Copter, Heli, Rover, Sub, Tracker, Blimp) dan INAV 9.1.0 |

## Isi repo

| Folder | Isi |
|---|---|
| [`hardware/kicad`](hardware/kicad) | Skematik, PCB utama, PCB daya, pustaka, dan model 3D |
| [`hardware/gerber`](hardware/gerber) | File siap kirim ke pabrik PCB |
| [`hardware/step`](hardware/step) | Kedua PCB lengkap dengan komponen, format STEP |
| [`firmware/inav`](firmware/inav) | Hex, target `FARHANF405`, dan patch |
| [`firmware/ardupilot`](firmware/ardupilot) | 7 firmware ArduPilot, bootloader, dan hwdef. [Daftar dan cara flash](firmware/README.md) |
| [`case`](case) | STL, plate Bambu Lab P1S, dan sumber OpenSCAD |
| [`docs`](docs) | Panduan rakit, wiring, skematik PDF, dan gambar |
| [`tools`](tools) | Skrip Python yang membangkitkan skematik, PCB, dan model 3D |

## Wiring

![Diagram wiring](docs/images/wiring.png)

Tabel pin lengkap ada di [docs/WIRING.md](docs/WIRING.md).

## Mulai

1. Cocokkan modul kamu dengan daftar di [panduan](docs/PANDUAN.md), lalu cetak PCB skala 1:1 untuk memeriksa ukurannya.
2. Pesan PCB dari `hardware/gerber`. PCB daya harus 2 oz.
3. Setel MP1584EN ke 5,2 V **sebelum** disambung ke PCB utama.
4. Rakit, lalu flash salah satu firmware lewat mode DFU.
5. Uji arah IMU, kompas, dan tegangan di meja sebelum terbang.

## Gambar

| PCB utama | PCB daya |
|---|---|
| ![PCB utama](docs/images/pcb_main_depan.png) | ![PCB daya](docs/images/pcb_power_depan.png) |

| Case | Plate cetak |
|---|---|
| ![Case](docs/images/case_header_lurus.png) | ![Plate](docs/images/plate_P1S.png) |

Skematik: [PCB utama](docs/schematics/skematik_main.pdf), [PCB daya](docs/schematics/skematik_power.pdf)

## Lisensi

* Desain hardware, case, skrip, dan dokumentasi: [MIT](LICENSE).
* Folder `firmware`: [GPL-3.0](LICENSES/GPL-3.0.txt), mengikuti [ArduPilot](https://github.com/ArduPilot/ardupilot) dan [INAV](https://github.com/iNavFlight/inav). Commit sumbernya ada di [firmware/README.md](firmware/README.md).
* Sebagian model 3D standar berasal dari pustaka KiCad, lisensinya ada di `hardware/kicad/pustaka/3d/LISENSI_model_KiCad.txt`.

Proyek ini tidak berafiliasi dengan Matek, WeAct, ArduPilot, atau INAV.

## Pembuat

**Muhamad Farhan Yusuf Almajid** ([@PTRFarhan](https://github.com/PTRFarhan))
