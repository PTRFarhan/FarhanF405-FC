# Firmware

Pilih **satu** firmware sesuai kendaraan. Semua file di sini khusus untuk FarhanF405-FC dan tidak cocok untuk board lain.

> [!WARNING]
> Semua firmware berhasil dikompilasi, tetapi belum diuji di hardware asli. Uji tanpa baling baling dulu.

## ArduPilot 4.7.3 stabil

| Kendaraan | Folder | Pasang pertama kali (DFU) | Pembaruan (Mission Planner) |
|---|---|---|---|
| Pesawat, flying wing, VTOL | [`ardupilot/plane`](ardupilot/plane) | `arduplane_with_bl.hex` | `arduplane.apj` |
| Multirotor | [`ardupilot/copter`](ardupilot/copter) | `arducopter_with_bl.hex` | `arducopter.apj` |
| Helikopter | [`ardupilot/heli`](ardupilot/heli) | `arducopter-heli_with_bl.hex` | `arducopter-heli.apj` |
| Mobil dan kapal | [`ardupilot/rover`](ardupilot/rover) | `ardurover_with_bl.hex` | `ardurover.apj` |
| Kapal selam | [`ardupilot/sub`](ardupilot/sub) | `ardusub_with_bl.hex` | `ardusub.apj` |
| Antenna tracker | [`ardupilot/antennatracker`](ardupilot/antennatracker) | `antennatracker_with_bl.hex` | `antennatracker.apj` |
| Balon udara (Blimp) | [`ardupilot/blimp`](ardupilot/blimp) | `blimp_with_bl.hex` | `blimp.apj` |

Blimp di sumber ini masih berlabel V4.7.0-dev, jadi anggap sebagai eksperimen.

## INAV 9.1.0

[`inav/inav_9.1.0_FARHANF405.hex`](inav/inav_9.1.0_FARHANF405.hex), satu file untuk pesawat, multirotor, dan rover. Jenis kendaraan dipilih di INAV Configurator, bawaannya pesawat.

## Cara flash

**Pasang pertama kali**
1. Lepas baterai, GPS, telemetri, dan baling baling.
2. Tahan tombol B0, colok USB, lalu lepas tombol.
3. Buka STM32CubeProgrammer, pilih USB, sambungkan, lalu hapus chip penuh.
4. Flash file `_with_bl.hex`, lalu cabut dan colok ulang USB.

**Ganti kendaraan ArduPilot**
1. Di Mission Planner buka Install Firmware, pilih Load custom firmware, lalu ambil file `.apj`.
2. Reset semua parameter ke bawaan. Parameter Plane tidak cocok untuk Copter, dan sebaliknya.
3. Ulangi kalibrasi akselerometer, kompas, dan radio.

## Catatan

* Untuk multirotor, ESC di pad daya berbagi batas 40 A **total**, bukan per motor. Untuk arus lebih besar pakai papan distribusi daya terpisah.
* Output satu kelompok timer harus memakai protokol yang sama: {1,2} {3,4,5,6} {7,8,9} {10}.
* Fitur yang jarang dipakai dimatikan supaya muat di flash 1 MB, mengikuti pengaturan Matek F405-WING.

## Sumber dan lisensi

Lisensi GPL-3.0. File biner dibangun dari sumber berikut ditambah file di folder ini.

| Firmware | Sumber | Commit |
|---|---|---|
| ArduPilot 4.7.3 | https://github.com/ArduPilot/ardupilot | `d9c5097c3d8333435712ffed86bca8ce00c4bb46` |
| INAV 9.1.0 | https://github.com/iNavFlight/inav | `e519b69b02e27c8bdc03b4a0889f1baaae211a54` |

**Kompilasi ArduPilot:** salin `ardupilot/FarhanF405` ke `libraries/AP_HAL_ChibiOS/hwdef/`, salin `ardupilot/FarhanF405_bl.bin` ke `Tools/bootloaders/`, lalu:

```
./waf configure --board FarhanF405
./waf plane copter heli rover sub antennatracker blimp
```

**Kompilasi INAV:** salin `inav/target_source/FARHANF405` ke `src/main/target/`, jalankan `git apply sdio_pullup.patch`, lalu `cmake` dan `ninja FARHANF405`.
