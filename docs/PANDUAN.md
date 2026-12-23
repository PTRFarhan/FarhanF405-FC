# FC F405 Modular, panduan rakit dan setup

Revisi 2.2, 24 Desember 2026.
Status: rancangan lolos pemeriksaan di komputer, **belum pernah dirakit atau diterbangkan**.

## 1. Periksa ini sebelum pesan PCB

1. **Dev board.** Rancangan memakai **WeAct STM32F405RGT6 Core Board V1.0/V1.1**: ukuran 33,22 x 41,60 mm, header 2 x 15 pin di kiri dan kanan, slot microSD di sisi bawah, USB-C di ujung. Kalau board kamu berbeda, jangan pesan PCB dulu.
2. **GY-BMI160** ukuran 18 x 13 mm, urutan pin VIN 3V3 GND SCL SDA CS SAO.
3. **GY-BMP280 3,3 V** urutan pin VCC GND SCL SDA CSB SDO.
4. **GY-271** urutan pin VCC GND SCL SDA DRDY.
5. **MP1584EN** ukuran 22 x 17 mm.

Cetak `hardware/kicad/main/main.kicad_pcb` skala 1:1 di kertas, lalu letakkan modul asli di atasnya. Urutan pin nomor 3 dan 4 mengikuti modul yang umum dijual dan belum dicocokkan dengan modul asli.

## 2. Pin mapping dibanding Matek F405-WING

| Fungsi | Matek | FC ini | Alasan |
|---|---|---|---|
| S1, S2 | PB7, PB6 | sama | |
| S3, S4 | PB0, PB1 | sama | |
| **S5, S6** | PC8, PC9 | **PB4, PB5** | PC8 dan PC9 dipakai microSD |
| S7, S8, S9, S10 | PB14, PB15, PA8, PA15 | sama | |
| UART1 (TELEM) TX, RX | PA9, PA10 | sama | |
| UART2 (RC) TX, RX | PA2, PA3 | sama | |
| **UART3 (GPS) TX, RX** | PC10, PC11 | **PB10, PB11** | PC10 dan PC11 dipakai microSD |
| UART4 TX, RX | PA0, PA1 | sama | |
| **UART5 TX, RX** | PC12, PD2 | **tidak ada** | Kedua pin dipakai microSD dan UART5 tidak punya pin lain |
| UART6 TX, RX | PC6, PC7 | sama | |
| I2C1 SCL, SDA | PB8, PB9 | sama | 2 soket JST |
| **I2C2 SCL, SDA** | PB10, PB11 | **berbagi soket GPS** | ArduPilot: aktif dengan BRD_ALT_CONFIG=2, UART3 jadi mati. INAV: tidak tersedia |
| IMU SPI1 CS, SCK, MISO, MOSI | PA4, PA5, PA6, PA7 | sama | |
| OSD SPI2 CS, SCK, MISO, MOSI | PB12, PB13, PC2, PC3 | sama | di header AUX, modul OSD opsional |
| **microSD** | SPI3 PB3, PB4, PB5, PC14 | **SDIO PC8 sampai PC12, PD2** | slot bawaan dev board |
| Tegangan baterai | PC0 | sama | pembagi 10k dan 1k, skala 11 |
| Sensor arus | PC1 | tidak dipasang | tidak dibutuhkan |
| RSSI | PC5 | sama | header AUX |
| Airspeed analog | tidak ada di hwdef | PC4 | header AUX |
| **Buzzer** | PC15 | **PB3** | PC15 terhubung ke kristal 32 kHz |
| **LED** | PA13, PA14 | **PB2** | LED biru dev board, SWD tetap bebas |

Kelompok timer ArduPilot: {1,2} {3,4,5,6} {7,8,9} {10}. Kelompok timer INAV: {1,2} {3,4,5,6} {7,8} {9} {10}, dan S7 serta S8 tidak mendukung DShot di INAV. Output satu kelompok harus memakai protokol yang sama, misalnya semua PWM atau semua DShot.

## 3. Tata letak v2

Papan memanjang 49 x 59,2 mm. Panah DEPAN menunjuk arah hidung pesawat.

| Sisi | Isi |
|---|---|
| Depan | BAT+ dan BAT- (papan bawah), USB-C, soket I2C kedua |
| Kiri, depan ke belakang | UART6, TELEM (UART1), I2C1 |
| Kanan, depan ke belakang | GPS (UART3), RC (UART2), UART4 |
| Belakang | ESC+ dan ESC- (papan bawah), header S1 sampai S10, AUX, jumper VX>5V, microSD |

* JST XH 4 pin. Soket kiri dan kanan dari depan ke belakang: **5V, G, TX, RX** atau **5V, G, SCL, SDA**. Soket depan dari kiri ke kanan: 5V, G, SCL, SDA. TX dari FC masuk ke RX perangkat.
* Header S1 sampai S10: baris dalam S, baris tengah V, baris tepi GND.
* **Pin header lurus.** Colokan servo masuk dari atas. Colokan di S5 sampai S10 menutup jalan keluar microSD, jadi cabut dulu saat mengambil kartu. Log juga bisa diambil lewat USB tanpa mencabut kartu: Mission Planner untuk ArduPilot, mode Mass Storage untuk INAV. Mode itu ikut terkompilasi, tetapi belum diuji di board ini.
* AUX baris tepi: 5V, 3V3, SCK, MI, RSS. Baris dalam: G, BZ, CS, MO, ASP.
* Buzzer harus modul 3 pin yang punya transistor.
* Pin RSSI dan airspeed maksimal 3,3 V.

### Dev board bisa dicopot pasang

Dev board duduk di **dua soket cewek 2x15 tinggi 8,5 mm** yang disolder ke PCB utama. Header cowok disolder ke dev board, kakinya mengarah ke **bawah** (sisi microSD).

| Ukuran dari permukaan PCB utama | Tinggi |
|---|---|
| Puncak pin sensor | 5,0 mm |
| Sisi bawah slot microSD | 9,1 mm |
| Sisi bawah dev board | 11,0 mm (soket 8,5 + plastik header 2,5) |
| Puncak USB-C | 15,9 mm |
| Atap case sisi dalam | 17,0 mm |

Cara mencopot: buka 4 baut, angkat tutup case, lalu tarik dev board lurus ke atas dari kedua sisi. Case punya tiang yang menahan dev board supaya tidak lepas saat terbang, dengan celah 0,4 mm di depan. Kalau soket kamu bukan 8,5 mm, ubah `sock` di `case.scad` menjadi tinggi soket ditambah 2,5.

### Melihat model 3D

Buka `main.kicad_pcb` atau `power.kicad_pcb`, lalu tekan Alt+3. Jangan pindahkan folder `pustaka` dari posisinya. Model modul digambar sendiri berdasarkan ukuran modul, jadi letak chip kecil di atasnya hanya perkiraan. Tinggi modul sensor dan MP1584EN juga perkiraan.

## 4. Daftar komponen

| Komponen | Jumlah |
|---|---|
| WeAct STM32F405RGT6 | 1 |
| GY-BMI160, GY-BMP280 3,3 V, GY-271 | masing masing 1 |
| Modul MP1584EN 22 x 17 mm | 1 |
| Dioda Schottky 1N5822 | 2 |
| Resistor 1/4 W 1%: 10k dan 1k | masing masing 1 |
| Kapasitor keramik 100 nF kaki 5 mm | 1 |
| Elko 100 uF 35 V, 8 x 11,5 mm | 1 |
| JST XH 4 pin lurus (B4B-XH-A) | 7 |
| Pin header cowok lurus 2,54 mm | 3x10 (atau tiga buah 1x10), 2x5, 1x2, 2x4, plus untuk sensor |
| Pin header cewek 2,54 mm tinggi 8,5 mm | 2x15 dua buah, 2x4 satu buah |
| Jumper 2,54 mm | 1 |
| Baut M3 x 25 dan mur M3 | 4 pasang |

PCB: dua papan, masing masing 49 x 59,2 mm, 2 lapis, tebal 1,6 mm. Papan `power` **harus tembaga 2 oz** untuk 40 A, karena arus sekarang melintas dari depan ke belakang. File untuk pabrik ada di folder `hardware/gerber`.

## 5. Urutan rakit

1. PCB daya: solder R1, R2, C2, D1, D2 (garis dioda ke pad K), lalu C1 ditidurkan.
2. Solder MP1584EN. **Jangan sambungkan ke PCB utama dulu.**
3. Beri masukan 12 V lewat power supply dengan batas arus. Putar trimpot MP1584EN sampai **5,2 V** di OUT+. Modul baru sering keluar jauh di atas 5 V.
4. Ukur pin LINK 5V. Nilainya sekitar 4,8 sampai 5,0 V. Matikan, lalu solder soket cewek LINK 2x4.
5. PCB utama: solder sensor dengan pin header, chip menghadap atas. Potong kaki yang menonjol supaya tidak menyentuh dev board. Ganjal ujung BMI160 dengan busa tipis.
6. Cocokkan tulisan pada modul dengan tulisan di PCB, pin demi pin. Kalau urutannya terbalik, jangan disolder.
7. Solder header cewek dev board, semua JST, header S1 sampai S10, AUX, dan JP1.
8. Header cowok LINK 2x4 dipasang dari **sisi bawah** PCB utama.
9. Solder kabel baterai dan ESC 12 AWG di PCB daya. Lapisi seluruh pad BAT dan ESC dengan timah tebal, dan isi semua lubangnya sampai tembus. Cek dengan multimeter bahwa BAT+ dan BAT- tidak hubung singkat.

## 6. Sumber daya 5V

* Sumber 1: baterai ke MP1584EN lalu D1.
* Sumber 2: BEC dari ESC lewat rel V, jumper JP1, lalu D2. Pasang JP1 **hanya kalau BEC ESC 5,5 V atau kurang**. Untuk servo HV, lepas JP1.
* Kedua sumber boleh aktif bersamaan karena dipisah dioda. Rel servo tidak diberi daya oleh MP1584EN.
* Rentang baterai yang disarankan **2S sampai 4S**. Batas modul 28 V terlalu dekat dengan 6S penuh saat colok baterai.

## 7. Flash firmware

Pilih salah satu. Untuk keduanya: lepas GPS dan telemetri, tahan tombol B0, colok USB, lalu lepas tombol. **Jangan pakai firmware revisi 1**, karena arah IMU berbeda.

**ArduPilot** (`firmware/ardupilot`): ArduPlane 4.8.0-dev, commit 63c1638. Flash `arduplane_with_bl.hex` lewat STM32CubeProgrammer. Pembaruan berikutnya cukup file `.apj` dari Mission Planner. Ini versi pengembangan, jadi untuk terbang lebih aman kompilasi ulang dari rilis stabil: salin `FarhanF405` ke `libraries/AP_HAL_ChibiOS/hwdef/`, salin `FarhanF405_bl.bin` ke `Tools/bootloaders/`, lalu `./waf configure --board FarhanF405` dan `./waf plane`.

**INAV** (`firmware/inav`): INAV 9.1.0 rilis stabil, target FARHANF405. Di INAV Configurator versi 9 buka Firmware Flasher, pilih Load firmware [Local], ambil `inav_9.1.0_FARHANF405.hex`, aktifkan Full chip erase, lalu flash.

Bawaan INAV: platform airplane, RC CRSF atau ELRS di UART2, GPS di UART3, blackbox ke microSD, skala baterai 1100. Kompilasi ulang: salin `target_source/FARHANF405` ke `src/main/target/`, jalankan `git apply sdio_pullup.patch`, lalu `cmake` dan `ninja FARHANF405`. Patch itu mengaktifkan pull-up internal jalur microSD karena dev board hanya punya pull-up di satu jalur data.

Pindah dari ArduPilot ke INAV atau sebaliknya harus lewat mode DFU dengan hapus chip penuh. Parameter lama hilang.

## 8. Cek di meja sebelum terbang

1. **Arah IMU.** Panah DEPAN ada di sisi USB-C dan baterai. Angkat hidung, horizon di Mission Planner atau model 3D di INAV Configurator harus menunjukkan pitch naik. Miring kanan harus roll kanan. Kalau salah, ganti AHRS_ORIENTATION di ArduPilot atau Board Alignment di INAV. Rotasi di kedua firmware diturunkan dari panah pada foto modul, jadi wajib diuji.
2. Cocokkan tegangan baterai dengan multimeter, koreksi BATT_VOLT_MULT.
3. ELRS atau CRSF langsung jalan di soket RC. Untuk PPM di ArduPilot set BRD_ALT_CONFIG=1. SBUS butuh inverter luar.
4. Pastikan log tertulis di microSD.
5. **Kompas.** GY-271 berada tepat di atas jalur 40 A. Tembaga positif dan negatif sudah ditumpuk supaya medannya berkurang, tetapi heading tetap bisa kacau saat gas naik. Kalau GPS kamu punya kompas, pakai yang itu dan lepas GY-271. Dua kompas dengan alamat I2C sama juga akan bentrok.
6. Uji arus bertahap 10, 20, 30, lalu 40 A sambil memantau suhu pad. Angka 40 A adalah hasil hitungan: jalur positif sekitar 0,5 miliohm, 0,8 W, dan naik kira kira 14 derajat untuk 2 oz. Dengan 1 oz kenaikannya sekitar 36 derajat.

## 9. Case

Ukuran luar 53,4 x 63,6 x 37,8 mm. Pixhawk 6C lebih panjang dan jauh lebih tipis. Cetak `case_bawah`, `case_atas`, `case_spacer`. Bagian atas dicetak dengan atap menempel di bed dan support aktif. PETG atau ASA lebih tahan panas daripada PLA. Ruang atap dihitung tanpa header SWD dev board. Kalau header itu disolder, ubah `roof_clear` jadi 5.6 di `case.scad`.

**Cetak 1 plate:** buka `case/case_1_plate_P1S.3mf` di Bambu Studio, lalu slice ulang. File ini memuat semua part untuk Bambu Lab P1S dengan profil SUNLU PLA+ 2.0. Cadangannya `case/case_1_plate.stl`. Gambarnya ada di `docs/images/plate_P1S.png`.
