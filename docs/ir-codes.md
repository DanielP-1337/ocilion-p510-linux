# Ocilion P510 · Alle 41 Infrarotbefehle

[Projekt](../README.md) · [ESPHome einrichten](../esphome/README.md) · [Tasten in YAML](../esphome/packages/p510-ir.yaml)

**Für den ersten Test** die Taste **OK** senden. Sie hat die RC-5-Systemadresse `0x0A` (10) und den Befehl `0x57` (87). Die Nummer **20** bezeichnet ihre Position in der Herstellerzeichnung.

| Parameter | Einstellung für alle Tasten |
|---|---|
| Protokoll | RC-5, bei der M-net P510 als SAT2 geführt |
| Systemadresse | `0x0A` |
| Trägerfrequenz | 36 kHz |
| Sendeaktion in ESPHome | `remote_transmitter.transmit_rc5` |

Die Zuordnung stammt aus [Ocilions RC-5-Dokumentation vom 3. März 2022, Seite 2](https://ocilion.com/assets/files/RC5-Codes_RG_1_0_de.pdf#page=2) für die Serien P4x und P5x. Das [M-net-Handbuch, Seite 26](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=26) bestätigt RC-5 und die Trägerfrequenz für `STB-P510/220`. Die dort ebenfalls genannte Variante r-Step kommt hier nicht zum Einsatz.

Die Spalte **Nr.** folgt der Zeichnung von Ocilion. **ID** ist die interne ESPHome-ID. Home Assistant vergibt eigene Entitätsnamen.

## Navigation und Start

| Taste | Hex | Dezimal | Nr. | ID |
|---|---|---:|---:|---|
| OK | `0x57` | 87 | 20 | `p510_ok` |
| Hoch | `0x50` | 80 | 18 | `p510_up` |
| Runter | `0x51` | 81 | 22 | `p510_down` |
| Links | `0x55` | 85 | 19 | `p510_left` |
| Rechts | `0x56` | 86 | 21 | `p510_right` |
| Zurück | `0x40` | 64 | 23 | `p510_back` |
| Home | `0x2F` | 47 | 27 | `p510_home` |
| Profil | `0x0F` | 15 | 1 | `p510_profile` |
| TV ein oder aus | `0x0C` | 12 | 2 | `p510_power_tv` |

## Fernsehen und Suche

| Taste | Hex | Dezimal | Nr. | ID |
|---|---|---:|---:|---|
| TV | `0x71` | 113 | 25 | `p510_tv` |
| Info | `0x41` | 65 | 15 | `p510_info` |
| Teletext | `0x2E` | 46 | 14 | `p510_text` |
| Suche | `0x2B` | 43 | 17 | `p510_search` |
| Zurück in der Suche | `0x26` | 38 | 12 | `p510_search_back` |
| Seite zurück | `0x49` | 73 | 24 | `p510_page_prev` |
| Seite vor | `0x4A` | 74 | 16 | `p510_page_next` |
| Kanal hoch | `0x20` | 32 | 28 | `p510_channel_up` |
| Kanal runter | `0x21` | 33 | 31 | `p510_channel_down` |
| Lauter | `0x10` | 16 | 26 | `p510_volume_up` |
| Leiser | `0x11` | 17 | 29 | `p510_volume_down` |
| Stumm | `0x0D` | 13 | 30 | `p510_mute` |

## Ziffern

| Taste | Hex | Dezimal | Nr. | ID |
|---|---|---:|---:|---|
| Ziffer 0 | `0x00` | 0 | 13 | `p510_digit_0` |
| Ziffer 1 | `0x01` | 1 | 3 | `p510_digit_1` |
| Ziffer 2 | `0x02` | 2 | 4 | `p510_digit_2` |
| Ziffer 3 | `0x03` | 3 | 5 | `p510_digit_3` |
| Ziffer 4 | `0x04` | 4 | 6 | `p510_digit_4` |
| Ziffer 5 | `0x05` | 5 | 7 | `p510_digit_5` |
| Ziffer 6 | `0x06` | 6 | 8 | `p510_digit_6` |
| Ziffer 7 | `0x07` | 7 | 9 | `p510_digit_7` |
| Ziffer 8 | `0x08` | 8 | 10 | `p510_digit_8` |
| Ziffer 9 | `0x09` | 9 | 11 | `p510_digit_9` |

## Wiedergabe

| Taste | Hex | Dezimal | Nr. | ID |
|---|---|---:|---:|---|
| Wiedergabe oder Pause | `0x35` | 53 | 33 | `p510_play_pause` |
| Stopp | `0x36` | 54 | 36 | `p510_stop` |
| Zurückspulen | `0x32` | 50 | 32 | `p510_rewind` |
| Vorspulen | `0x34` | 52 | 34 | `p510_fast_forward` |
| Vorheriger Titel | `0x39` | 57 | 35 | `p510_previous` |
| Nächster Titel | `0x37` | 55 | 37 | `p510_next` |

## Farbtasten

| Taste | Hex | Dezimal | Nr. | ID |
|---|---|---:|---:|---|
| Rot | `0x6B` | 107 | 38 | `p510_red` |
| Grün | `0x6C` | 108 | 39 | `p510_green` |
| Gelb | `0x6D` | 109 | 40 | `p510_yellow` |
| Blau | `0x6E` | 110 | 41 | `p510_blue` |

## Hinweise zur Belegung

- **Zurück** (`0x40`) und **Zurück in der Suche** (`0x26`) sind getrennte Befehle.
- **TV ein oder aus** ist die Bezeichnung der Taste 2 bei Ocilion. Welche Reaktion sie auslöst, hängt vom Empfänger ab. Die Konfiguration enthält keine herstellerspezifischen Codes für ein separates Fernsehgerät.
- Befehle ab `0x40` verwenden das zusätzliche Befehlsbit im RC-5-Rahmen. Den vollen Wert übergeben. Der [ESPHome-Encoder](https://api-docs.esphome.io/rc5__protocol_8cpp_source) übernimmt dieses Bit, das Toggle-Bit und die 36-kHz-Modulation.
