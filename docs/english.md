# Ocilion P510 UHD and EKT DIN4805vOCL

[Deutsch](../README.md) · [Board photos](hardware.md) · [Source analysis](Ocilion_P510_Quellenanalyse.md) · [MIT](../LICENSE)

Can an M-net TVplus P510 run a custom Linux kernel from microSD while leaving internal storage untouched? The eventual goal is to reuse the box with Home Assistant, for example as a local HDMI dashboard.

**26 December 2026** · We have no verified custom microSD boot, working image, serial capture or confirmed UART pinout for this board. Reports that identify both the board revision and the source of the running kernel would be particularly useful.

| [Top](../images/p510-front.webp) | [Board ID](../images/p510-detail.webp) | [Bottom](../images/p510-back.webp) |
|:---:|:---:|:---:|
| [![Top of P510 board](../images/p510-front.webp)](../images/p510-front.webp) | [![DIN4805vOCL silkscreen](../images/p510-detail.webp)](../images/p510-detail.webp) | [![Underside with device label redacted](../images/p510-back.webp)](../images/p510-back.webp) |

## Hardware and software evidence

The board reads `DIN4805vOCL` and `20210709`. [Ocilion](https://ocilion.com/assets/files/ocilion-P510_EN.pdf) lists an MT5251A, four Cortex-A55 cores, Mali-G52 graphics, 2 GB DDR4 and 8 GB eMMC. The heatsink covers the SoC. The exact chip and storage on this unit still need independent confirmation. The [EKT DIN4805v specification](https://manuals.plus/m/3be4f2e4393c0f9eb41f1a1c9753744fcf83e5edd4628004ffa5291ff491f77a) lists a different flash configuration.

[M-net's manual, page 6](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=6) reserves the slot for service or operator-directed use. Card detection, checking for updates and mounting a filesystem do not establish where the kernel came from.

The [Ocilion source downloads](https://ocilion.com/compliance) include a Linux 4.4.35 archive matching kernel.org and a partial U-Boot v2015.04 tree. The latter includes a Samsung SMDK2410 configuration and build changes pointing to `mkimage`. Neither archive supplies the P510 boot order. The [offline checker](../tools/check_sources.py) reproduces the [inventory](source-inventory.json) from the three archives linked in the [analysis](Ocilion_P510_Quellenanalyse.md).

## Infrared remote for Home Assistant

The [41 RC-5 commands](ir-codes.md) include **OK** (address `0x0A`, command `0x57`, 36 kHz) for the initial remote control prompt. The [XIAO ESP32C3](../esphome/p510-xiao-esp32c3.yaml), [classic ESP32](../esphome/p510-esp32.yaml) and [ESP8266 D1 mini](../esphome/p510-esp8266.yaml) configurations share one [button package](../esphome/packages/p510-ir.yaml) under `packages/`.

For a close-range test, connect XIAO D1 (GPIO3) through a 330 Ω resistor to the IR LED anode. Connect its cathode to XIAO GND. All three boards can use the **BC337 or BC547** driver shown in the [schematic](../images/p510-ir-treiber.svg). Choose one circuit and keep the P510 electrically separate. The [setup guide](../esphome/README.md) covers installation and testing. All three builds passed with ESPHome 2026.12.2. The receiver and the salvaged Tesvor X500 LED still need a physical test.

## First multimeter readings

[![Board underside with TP24, TP23, TP22 and contacts D1 to D4](../images/uart-back.png)](../measurements/P510_UART_Rueckseite.pdf)

Keep the HDMI connector at the top. On the underside, D1 through D4 identify the four square openings in the black socket, top to bottom. Row C is the separate, offset row of empty plated holes. TP24, TP23 and TP22 are immediately to the left of D. The [rear worksheet](../measurements/P510_UART_Rueckseite.pdf) and [front worksheet](../measurements/P510_UART_Messblatt.pdf) show the exact positions.

The [first measurements on this board](../measurements/01-multimeter.md) place TP24, D1, D4, C1 and C4 on ground. The meter showed continuity within each of two further groups, TP23/D2/C2 and TP22/D3/C3. Both groups read a steady **3.29 V** relative to ground. Identical DC readings alone cannot establish continuity between the groups or identify UART TX and RX.

Disconnect all cables and verify that the board is unpowered before checking resistance. Confirm ground and determine the signal voltage with a scope before attaching any receiver. Connect only ground and a compatible receiver input to the suspected board TX with the box turned off. Leave adapter TX and VCC disconnected. [EKT's example](https://developers.ekt-digital.com/development/connection/) uses 115200 baud, 8N1, no flow control on a different box. Treat that as a starting hypothesis.

## microSD activity at power-up

The [microSD measurement guide in German](microsd.md) and [annotated board photo](../images/P510_microSD_Messhilfe.png) cover two cold starts with and without a card. TP24 is confirmed ground. **Pads E and G are candidates for CLK and CMD.** Verify continuity to card contacts 5 and 3 with an unpowered passive breakout and check the signal levels before attaching the analyzer.

The [SD-mode setup](../pulseview/P510_microSD.pvs) assigns D0 to CLK and D1 to CMD. Set **12 MHz, 100 million samples, no trigger** on the analyzer. To try the decoder offline, save the [synthetic recording](../pulseview/examples/P510_microSD_Demo.sr) and [matching setup](../pulseview/examples/P510_microSD_Demo.pvs) in the same folder and open the recording. Expect CMD0, CMD8, CMD55 and ACMD41. We have no hardware capture yet. A block read alone would leave the kernel source unresolved.

## UART quick start in PulseView

The [measurement guide](uart.md), [PulseView walkthrough](pulseview.md) and [printable worksheet](../measurements/P510_PulseView.pdf) cover the eight-channel, 24 MHz USB logic analyzer. The following settings are starting points for a passive capture.

1. With the P510 unplugged, map D1–D4 to verified ground and TP24, TP23 and TP22. Switch the meter to DC volts before applying power. Measure each contact against confirmed ground. Verify signal extremes with a scope. Check the actual analyzer input ratings and thresholds. The [MCU123 FX2 example](https://sigrok.org/wiki/MCU123_Saleae_Logic_clone) specifies a minimum high of 2.0 V, so a 1.8 V signal may need level translation.
2. After checking the levels, disconnect power and connect analyzer GND to TP24, CH0 to TP23 (socket D2) and CH1 to TP22 (socket D3). Leave CH2–CH7 and all power pins disconnected. PulseView channel D1 and socket contact D1 are independent labels.
3. In a fresh session select the USB device (`fx2lafw` if compatible). With channels named D0–D7, use the arrow next to **Open** → **Restore Session Setup…** to load [P510_UART.pvs](../pulseview/P510_UART.pvs) once. Each of D0, D1 and D2 has its own UART decoder with TX assigned and RX unset. D3–D7 are disabled. Remove any unused decoders and disable the corresponding inputs.
4. Set **2 MHz, 20 million samples, no trigger** on the device. PulseView 0.4.2 does not load these settings from a `.pvs` file. Click **Run**, then power up the P510 without a microSD card. The 10-second window starts when capture begins.
5. The decoders start at **115200 baud, 8N1, LSB first, no inversion, ASCII**. One bit lasts approximately 8.68 µs. The template was tested with synthetic data. Confirm readable output on a second cold boot.

Keep `.sr` captures and personal `.pvs` setup files in `private/`. Please share only redacted observations. Remove serial numbers, barcodes, MAC addresses, credentials and subscriber information from photos and logs.
