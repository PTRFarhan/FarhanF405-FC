# Wiring

![Diagram wiring](images/wiring.png)

## Soket JST XH 4 pin

| Soket | Port | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Pin STM32 (3, 4) |
|---|---|---|---|---|---|---|
| UART6 | SERIAL6 / UART6 | 5V | GND | TX6 | RX6 | PC6, PC7 |
| TELEM | SERIAL1 / UART1 | 5V | GND | TX1 | RX1 | PA9, PA10 |
| I2C1 (kiri dan depan) | I2C1 | 5V | GND | SCL | SDA | PB8, PB9 |
| GPS | SERIAL3 / UART3 | 5V | GND | TX3 | RX3 | PB10, PB11 |
| RC | SERIAL7 / UART2 | 5V | GND | TX2 | RX2 | PA2, PA3 |
| UART4 | SERIAL4 / UART4 | 5V | GND | TX4 | RX4 | PA0, PA1 |

TX dari FC masuk ke RX perangkat, dan sebaliknya. Nomor SERIAL berlaku untuk ArduPilot.

## Pin header belakang

| Output | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Pin STM32 | PB7 | PB6 | PB0 | PB1 | PB4 | PB5 | PB14 | PB15 | PA8 | PA15 |

Baris dalam S (sinyal), baris tengah V (rel servo), baris tepi GND.

| AUX | Kolom 1 | Kolom 2 | Kolom 3 | Kolom 4 | Kolom 5 |
|---|---|---|---|---|---|
| Baris tepi | 5V | 3V3 | SCK (PB13) | MISO (PC2) | RSSI (PC5) |
| Baris dalam | GND | Buzzer (PB3) | CS (PB12) | MOSI (PC3) | Airspeed (PC4) |

## Sensor di papan

| Modul | Bus | Pin |
|---|---|---|
| GY-BMI160 | SPI1 | CS PA4, SCK PA5, MISO PA6, MOSI PA7 |
| GY-BMP280 | I2C1, alamat 0x76 | PB8, PB9 |
| GY-271 | I2C1 | PB8, PB9 |
| microSD dev board | SDIO 4 bit | PC8, PC9, PC10, PC11, PC12, PD2 |
| Tegangan baterai | ADC, pembagi 10k / 1k | PC0 |

## Daya

```
Baterai BAT+ ──┬── ESC+
               ├── MP1584EN (5,2 V) ── D1 1N5822 ──┬── 5V FC
               └── 10k ── PC0 ── 1k ── GND         │
BEC ESC ── rel V ── jumper VX>5V ── D2 1N5822 ─────┘
```

Pasang jumper VX>5V hanya kalau BEC ESC maksimal 5,5 V. Rel servo tidak diberi daya oleh MP1584EN.
