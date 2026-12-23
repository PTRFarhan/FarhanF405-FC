/*
 * This file is part of INAV.
 *
 * INAV is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * INAV is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with INAV.  If not, see <http://www.gnu.org/licenses/>.
 */

/*
 * FARHANF405 : FC F405 Modular, Muhamad Farhan Yusuf Almajid
 * WeAct STM32F405RGT6 core board + GY-BMI160 (SPI1) + GY-BMP280 + GY-271 (I2C1)
 * microSD bawaan core board lewat SDIO 4 bit
 */

#pragma once

#define TARGET_BOARD_IDENTIFIER "FYF4"
#define USBD_PRODUCT_STRING     "FARHANF405"

#define LED0                    PB2     // LED biru core board, aktif HIGH
#define LED0_INVERTED

#define BEEPER                  PB3     // modul buzzer 3 pin, aktif HIGH
#define BEEPER_INVERTED

// *************** SPI1 : BMI160 *********************
#define USE_SPI
#define USE_SPI_DEVICE_1
#define SPI1_SCK_PIN            PA5
#define SPI1_MISO_PIN           PA6
#define SPI1_MOSI_PIN           PA7

#define USE_IMU_BMI160
#define IMU_BMI160_ALIGN        CW90_DEG
#define BMI160_CS_PIN           PA4
#define BMI160_SPI_BUS          BUS_SPI1

// *************** I2C1 : baro, kompas, soket I2C ****
#define USE_I2C
#define USE_I2C_DEVICE_1
#define I2C1_SCL                PB8
#define I2C1_SDA                PB9

#define USE_BARO
#define BARO_I2C_BUS            BUS_I2C1
#define USE_BARO_BMP280

#define USE_MAG
#define MAG_I2C_BUS             BUS_I2C1
#define USE_MAG_ALL

#define USE_RANGEFINDER
#define RANGEFINDER_I2C_BUS     BUS_I2C1
#define PITOT_I2C_BUS           BUS_I2C1
#define TEMPERATURE_I2C_BUS     BUS_I2C1

// *************** SPI2 : OSD opsional di header AUX **
#define USE_SPI_DEVICE_2
#define SPI2_SCK_PIN            PB13
#define SPI2_MISO_PIN           PC2
#define SPI2_MOSI_PIN           PC3
#define USE_MAX7456
#define MAX7456_CS_PIN          PB12
#define MAX7456_SPI_BUS         BUS_SPI2

// *************** SDIO : microSD core board *********
// PC8 D0, PC9 D1, PC10 D2, PC11 D3, PC12 CK, PD2 CMD
#define USE_SDCARD
#define USE_SDCARD_SDIO
#define SDCARD_SDIO_DMA         DMA_TAG(2,3,4)
#define SDCARD_SDIO_4BIT
#define SDCARD_SDIO_PULLUP      // core board hanya punya pull-up di D3
#define ENABLE_BLACKBOX_LOGGING_ON_SDCARD_BY_DEFAULT

// *************** UART ******************************
#define USE_VCP

#define USE_UART1               // TELEM
#define UART1_TX_PIN            PA9
#define UART1_RX_PIN            PA10
#define USE_UART2               // RC
#define UART2_TX_PIN            PA2
#define UART2_RX_PIN            PA3
#define USE_UART3               // GPS
#define UART3_TX_PIN            PB10
#define UART3_RX_PIN            PB11
#define USE_UART4
#define UART4_TX_PIN            PA0
#define UART4_RX_PIN            PA1
#define USE_UART6
#define UART6_TX_PIN            PC6
#define UART6_RX_PIN            PC7
#define SERIAL_PORT_COUNT       6       // VCP + UART 1 2 3 4 6

#define DEFAULT_RX_TYPE         RX_TYPE_SERIAL
#define SERIALRX_PROVIDER       SERIALRX_CRSF
#define SERIALRX_UART           SERIAL_PORT_USART2

// *************** ADC *******************************
#define USE_ADC
#define ADC_INSTANCE            ADC1
#define ADC1_DMA_STREAM         DMA2_Stream0
#define ADC_CHANNEL_1_PIN       PC0
#define ADC_CHANNEL_2_PIN       PC5
#define ADC_CHANNEL_3_PIN       PC4
#define VBAT_ADC_CHANNEL        ADC_CHN_1
#define RSSI_ADC_CHANNEL        ADC_CHN_2
#define AIRSPEED_ADC_CHANNEL    ADC_CHN_3
#define VBAT_SCALE_DEFAULT      1100    // pembagi 10k / 1k

#define DEFAULT_FEATURES        (FEATURE_TX_PROF_SEL | FEATURE_VBAT | FEATURE_TELEMETRY | FEATURE_GPS | FEATURE_BLACKBOX)

#define USE_DSHOT
#define USE_ESC_SENSOR
#define USE_SERIAL_4WAY_BLHELI_INTERFACE

#define TARGET_IO_PORTA         (0xffff & ~(BIT(13) | BIT(14)))
#define TARGET_IO_PORTB         0xffff
#define TARGET_IO_PORTC         0xffff
#define TARGET_IO_PORTD         (BIT(2))

#define MAX_PWM_OUTPUT_PORTS    10
