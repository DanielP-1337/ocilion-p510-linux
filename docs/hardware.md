# Platine und Modellvarianten

[Zur Übersicht](../README.md) · [Kontaktplan](uart.md) · [Start von microSD](boot.md)

Die Aufnahmen zeigen dasselbe Gerät von beiden Seiten. Die Seite mit HDMI und Netzwerk liegt jeweils oben. Dadurch wechselt die Netzteilbuchse von links oben auf der Vorderseite nach rechts oben auf der Rückseite.

## Sichtbare Merkmale

| Merkmal | Direkt am Gerät erkennbar | Offen |
|---|---|---|
| Platinenaufdruck | `DIN4805vOCL`, darunter `20210709` | Die Ziffernfolge ist keine bestätigte Firmware- oder Produktionsversion. |
| Etikett | Präfix `4805vOCL` auf der Rückseite | Der individuelle Teil und der Barcode sind auf dem veröffentlichten Foto abgedeckt. |
| Speicher | Zwei Nanya-Bausteine rechts neben dem Kühlkörper | Kapazität und Flash-Typ des konkreten Geräts sind noch nicht ausgelesen. |
| Funk | Aufdruck `AP6275SR3`, Koaxialkabel und Antennenanschlüsse | Treiber und nutzbare Funkmodi unter einem eigenen Linux sind offen. |
| Anschlüsse | Seitlicher microSD-Slot, USB-A, RJ45, HDMI, Netzteilanschluss, Taster | Die Bootfunktion von Taster und Steckplatz ist unbekannt. |
| Mögliche Diagnoseanschlüsse | J15, CN2, vier offene Kontakte am Rand und eine vierpolige Buchse auf der Rückseite | Die Funktion der mittleren Kontakte von C und D sowie die Belegung von J15 und CN2 sind offen. |

[![Detail mit Platinenaufdruck und Bauteilen](../images/p510-detail.webp)](../images/p510-detail.webp)

## Welche Daten lassen sich übertragen?

Das [M-net-Handbuch, S. 26](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=26) führt die M-net-Variante als `STB-P510/220`. Die [Ocilion-Anleitung](https://ocilion.com/assets/files/P510_T4HU2020_UM_4.0_de_en_fr_it.pdf#page=26) nennt für ihre Variante `STB-P510/020`. Vor einer Übertragung von Messwerten deshalb immer die Platinenkennung vergleichen.

| Datenblatt | CPU / GPU | Arbeitsspeicher | Interner Speicher |
|---|---|---|---|
| [Ocilion P510 IP](https://ocilion.com/assets/files/ocilion-P510_EN.pdf) | MT5251A, 4 × Cortex-A55, Mali-G52 | 2 GB DDR4 | 8 GB eMMC |
| [EKT DIN4805v, archiviertes Produktblatt](https://manuals.plus/m/3be4f2e4393c0f9eb41f1a1c9753744fcf83e5edd4628004ffa5291ff491f77a) | 4 × A55, Mali-G52 | 2 GB DDR4 | 512 MB NAND |

Die unterschiedlichen Flash-Angaben sind für jeden Bootversuch wichtig. Die Ähnlichkeit der Modellnamen reicht nicht aus, um Speicherlayout, Bootreihenfolge oder Pinbelegung der EKT-Grundvariante auf die Ocilion-Platine zu übertragen. Die Suche umfasst auch die Schreibweisen `MT5251` und `MTK 5251`.

Ocilion nennt für die P510 außerdem 100-Mbit/s-Ethernet, USB 3.0, HDMI und 12 V Versorgung. Die 12 V beziehen sich auf die Netzteilbuchse. Bei der [ersten Messung an dieser Platine](../measurements/01-multimeter.md) wurde TP24 als Masse identifiziert. An TP23 und TP22 zeigte das Multimeter jeweils 3,29 V an.

## Fotos in Originalauflösung

| Oberseite | Unterseite |
|:---:|:---:|
| [![P510 von oben](../images/p510-front.webp)](../images/p510-front.webp) | [![P510 von unten, Geräteetikett abgedeckt](../images/p510-back.webp)](../images/p510-back.webp) |

Alle drei Bilder haben 1536 × 2048 Pixel. Kühlkörper und Abschirmung können für die ersten Messungen montiert bleiben.
