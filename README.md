# Ocilion P510 UHD · Linux von microSD?

[English summary](docs/english.md) · [Hardware](docs/hardware.md) · [microSD messen](docs/microsd.md) · [UART](docs/uart.md) · [PulseView für UART](docs/pulseview.md) · [IR-Codes](docs/ir-codes.md) · [ESPHome](esphome/README.md) · [Quellenanalyse](docs/Ocilion_P510_Quellenanalyse.md) · [MIT](LICENSE)

Lässt sich die **M-net TVplus P510** mit der Platinenkennung **DIN4805vOCL** von einer microSD-Karte starten und für Home Assistant weiterverwenden? Ziel ist ein eigener Linux-Kernel, bei dem der interne Speicher unverändert bleibt.

**Stand vom 26. Dezember 2026** · Für diese Platine liegt bisher kein nachvollziehbarer Nachweis eines eigenen Kernelstarts von microSD vor. Es gibt noch keinen Bootlog, kein bestätigtes UART-Pinout und kein getestetes Image. Hier sind die überprüfbaren Befunde und die offenen Messungen dokumentiert.

| [Oberseite](images/p510-front.webp) | [Platinenkennung](images/p510-detail.webp) | [Unterseite](images/p510-back.webp) |
|:---:|:---:|:---:|
| [![Oberseite mit microSD-Slot links und Kühlkörper](images/p510-front.webp)](images/p510-front.webp) | [![DIN4805vOCL und 20210709 neben dem Kühlkörper](images/p510-detail.webp)](images/p510-detail.webp) | [![Unterseite mit Abschirmung und vierpoliger Buchse unten rechts](images/p510-back.webp)](images/p510-back.webp) |

## Was wir wissen

| Frage | Befund | Beleg |
|---|---|---|
| Welche Platine liegt vor? | Die Aufdrucke zeigen `DIN4805vOCL` und `20210709`. Die Modellfamilie EKT DIN4805v ist ein Anhaltspunkt für die Suche. | [Fotos und Varianten](docs/hardware.md) |
| Welcher SoC ist zu erwarten? | Ocilion nennt den MT5251A mit vier Cortex-A55-Kernen. Der Kühlkörper verdeckt die Chipbeschriftung dieses Geräts. | [P510-Datenblatt](https://ocilion.com/assets/files/ocilion-P510_EN.pdf) |
| Was kann der Kartenschacht? | M-net nennt Servicezwecke. Ob die frühe Firmware einen eigenen Kernel von der Karte lädt, ist offen. | [M-net-Handbuch, S. 6](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=6) |
| Was liefern die veröffentlichten Quellen? | Das Linux-Archiv stimmt mit 4.4.35 von kernel.org überein. Das Fastboot-Archiv enthält einen U-Boot-Auszug mit Hinweisen auf das Werkzeug `mkimage`. Eine passende Boardkonfiguration fehlt. | [Vergleich und Prüfsummen](docs/Ocilion_P510_Quellenanalyse.md) |
| Was wurde an Buchse D gemessen? | **D1 und D4** liegen auf Masse (TP24). An **D2 (TP23)** und **D3 (TP22)** zeigte das Multimeter jeweils konstant **3,29 V** an. Die Signalfunktionen sind offen. | [Messung 01 mit Zuordnung zu C1–C4](measurements/01-multimeter.md) |

## Wann greift die P510 auf die microSD-Karte zu?

Die [Messanleitung für den microSD-Slot](docs/microsd.md) vergleicht zwei Kaltstarts mit und ohne Karte. Das [beschriftete Platinenfoto](images/P510_microSD_Messhilfe.png) zeigt die neun Lötstellen und den bestätigten Massepunkt TP24. **E für CLK und G für CMD sind noch zu prüfen.**

Für den 8-Kanal-Analyzer mit 24 MHz gibt es eine [PulseView-Vorlage](pulseview/P510_microSD.pvs) für **D0 = CLK** und **D1 = CMD**. Am Gerät **12 MHz, 100 M Samples und keinen Trigger** einstellen. Zum Ausprobieren ohne Box die [synthetische Beispielaufnahme](pulseview/examples/P510_microSD_Demo.sr) mit der [gleichnamigen Konfiguration](pulseview/examples/P510_microSD_Demo.pvs) im selben Ordner öffnen. Ein Mitschnitt von der P510 steht aus.

## P510 ohne Originalfernbedienung bedienen

Für den Startdialog ist **OK** der erste Test. Ocilion gibt dafür RC-5 mit 36 kHz, Adresse `0x0A` und Befehl `0x57` an. Die [Tabelle mit allen 41 IR-Codes](docs/ir-codes.md) enthält auch die Nummern aus der Herstellerzeichnung.

Am [XIAO ESP32C3](esphome/p510-xiao-esp32c3.yaml) reicht für einen ersten Test im Nahbereich eine IR-LED mit 330 Ω Vorwiderstand an D1 (GPIO3). Der [Schaltplan](images/p510-ir-treiber.svg) zeigt auch den Treiber mit **BC337 oder BC547** für den XIAO, den klassischen ESP32 und den ESP8266 D1 mini. Die [ESPHome-Anleitung](esphome/README.md) führt durch Einrichtung und Test. Alle drei Konfigurationen wurden mit ESPHome 2026.12.2 kompiliert. Der Test an der Box steht aus.

## Startausgabe über die vierpolige Buchse untersuchen

[![Unterseite der P510 mit den drei Testpunkten und den Kontakten D1 bis D4](images/uart-back.png)](measurements/P510_UART_Rueckseite.pdf)

1. **Spannungsverlauf prüfen.** Beim Kaltstart nach dem [Messplan](docs/uart.md) TP23 und TP22 mit dem Oszilloskop auf kurze Impulse prüfen. Die Werte gehören ins [Messblatt zur Rückseite](measurements/P510_UART_Rueckseite.pdf).
2. **Kaltstart aufnehmen.** Wenn die Pegel zum Analyzer passen, die [PulseView-Anleitung für 8 Kanäle und 24 MHz](docs/pulseview.md) und [P510_UART.pvs](pulseview/P510_UART.pvs) verwenden. Für die beiden Messpunkte genügen zwei der drei vorbereiteten Decoder. Erste Testwerte sind 115200 Baud und 8N1 bei **2 MHz, 20 Millionen Samples und ausgeschaltetem Trigger**.
3. **Ausgabe prüfen.** Eine lesbare Startausgabe anhand der [Kriterien für einen microSD-Start](docs/boot.md) bewerten. Eine Meldung über einen Kartenleser allein lässt die Herkunft des Kernels offen.

Für die Werkbank gibt es ein [ausfüllbares PulseView-Kurzblatt](measurements/P510_PulseView.pdf). Das [Messblatt zur Oberseite](measurements/P510_UART_Messblatt.pdf) zeigt die weiteren Kandidaten A bis C. Alle drei PDF-Formulare lassen sich nach dem Herunterladen in einem PDF-Reader ausfüllen.

## Mitmachen

Hilfreich sind Messungen mit Platinenaufdruck, Firmwarestand, Bezugspunkt und anonymisiertem Logauszug. Eine [Vorlage](measurements/Protokoll.md) hält Versuchsaufbau und Beobachtung getrennt. Bitte vor dem Teilen Seriennummern, Barcodes, MAC-Adressen, Zugangsdaten und personenbezogene Angaben entfernen. Rohdateien können lokal unter `private/` bleiben.

## Lizenz

Die eigenen Texte, Fotos, Messblätter und das Prüfskript stehen unter der [MIT-Lizenz](LICENSE). Verlinkte Herstellerunterlagen, Zeichnungen und Quellarchive unterliegen ihren jeweiligen Lizenzen. Dies ist ein unabhängiges Community-Projekt.
