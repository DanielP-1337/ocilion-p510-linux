# Die P510 mit ESPHome per Infrarot bedienen

[Projekt](../README.md) · [Alle 41 IR-Codes](../docs/ir-codes.md) · [Schaltplan](../images/p510-ir-treiber.svg) · [Tastenpaket](packages/p510-ir.yaml)

Der ESP sendet die Tastendrücke direkt an den IR-Empfänger der Box. In Home Assistant erscheinen **41 Tasten**. Für den ersten Versuch genügt **OK**. Die Bluetooth-Fernbedienung und ein SwitchBot-Hub sind für diesen Weg entbehrlich.

## 1. Board auswählen

| Board | Gerätedatei | IR-Ausgang | Schlüssel in `secrets.yaml` |
|---|---|---|---|
| Seeed Studio XIAO ESP32C3 | [p510-xiao-esp32c3.yaml](p510-xiao-esp32c3.yaml) | GPIO3, Pin D1 | `p510_xiao_esp32c3_key` |
| Klassischer ESP32, z. B. DevKit mit ESP32-WROOM-32 | [p510-esp32.yaml](p510-esp32.yaml) | GPIO23, Pin IO23 | `p510_esp32_key` |
| ESP8266, Wemos/LOLIN D1 mini | [p510-esp8266.yaml](p510-esp8266.yaml) | GPIO4, Pin D2 | `p510_esp8266_key` |

Beim [XIAO ESP32C3](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/#pin-map) ist **D1 der GPIO3**. GPIO23 gehört zum [klassischen ESP32](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html). Beide nutzen das [RMT-Modul](https://esphome.io/components/remote_transmitter/) für das Timing. Beim [ESP8266 D1 mini](https://docs.wemos.cc/en/latest/d1/d1_mini_3.1.0.html) kann das Senden kurzzeitig das WLAN blockieren. Die Bezeichnungen D1 und D2 in der Tabelle beziehen sich auf das jeweilige Mikrocontrollerboard. Die Buchse D der P510 bleibt frei.

## 2. IR-LED aus der Tesvor-X500-Fernbedienung

Die [X500-Anleitung, Abschnitt 6](https://manuals.plus/m/a989c8f5dc08365a4f596d74331ab3541e4983330ca55567431f102b99e013b9_optim.pdf#page=4) nennt einen Infrarotsender. Wellenlänge und zulässiger Strom der verbauten LED sind unbekannt. **940 nm sind plausibel** und passen laut [Vishay](https://www.vishay.com/docs/80073/general.pdf) gut zu üblichen IR-Empfängern. Die **36 kHz** der P510 sind die Modulationsfrequenz, die der ESP erzeugt. Deshalb kann eine LED aus einer Fernbedienung mit anderer Modulation funktionieren.

1. Solange die Fernbedienung funktioniert, lässt sich mit einer IR-empfindlichen Kamera prüfen, welches Bauteil vorne beim Tastendruck aufleuchtet. Eine Kamera mit IR-Sperrfilter zeigt eventuell nichts. Ein Kamerabild liefert keine Wellenlänge.
2. Batterien entnehmen. Einbaurichtung vor dem Auslöten fotografieren. Die folgenden Anschlüsse gelten für eine einzelne, zweipolige IR-Sendediode.
3. Die ausgelötete LED im [Diodentest](https://www.fluke.com/de-de/mehr-erfahren/blog/digitalmultimeter/anleitung-zum-pruefen-von-dioden) prüfen. Bei angezeigter Durchlassspannung liegt die rote Prüfspitze an der Anode und die schwarze an der Kathode. Die LED nur mit Vorwiderstand betreiben.

## 3. Sender aufbauen

Für den ersten **OK**-Test am XIAO ESP32C3 genügt **Variante A mit 330 Ω**. Wer den GPIO entlasten möchte, nimmt **Variante B mit BC337 oder BC547**. Beide Varianten schalten bei HIGH ein und nutzen dieselbe XIAO-Konfiguration.

[![A verbindet D1 am XIAO über 330 Ω und die IR-LED mit GND. B verwendet einen BC337 oder BC547 mit 2,2 kΩ, 10 kΩ und 220 Ω.](../images/p510-ir-treiber.svg)](../images/p510-ir-treiber.svg)

Nur **eine** Variante aufbauen. Vor dem Verdrahten USB und ggf. den Akku trennen. Danach den ESP per USB versorgen. **Keine elektrische Verbindung zur P510 oder zur Tesvor-Platine herstellen.**

### A · Direkt am XIAO ESP32C3

1. **D1 (GPIO3)** über **330 Ω** mit der **Anode (+)** der ausgelöteten IR-LED verbinden.
2. Die **Kathode (−)** mit **GND am XIAO** verbinden. Der GPIO liefert den LED-Strom. Die Anschlüsse 3V3 und 5V bleiben frei.

Bei 3,3 V am GPIO und angenommenen 1,2 V Durchlassspannung fließen während der HIGH-Phase rechnerisch **6,4 mA** (`(3,3 V − 1,2 V) / 330 Ω`). Die tatsächliche [Ausgangsspannung des ESP32-C3](https://documentation.espressif.com/esp32-c3_datasheet_en.pdf#page=56) kann unter Last etwas niedriger sein. Für den ersten Versuch die LED aus 10 bis 20 cm auf die Box richten.

### B · Mit BC337 oder BC547

Bei dieser Variante liefert der 3V3-Anschluss den LED-Strom. Der GPIO steuert nur die Basis über R1 an. **BC547A, BC547B und BC547C** eignen sich für den hier berechneten Strom. Beim Wechsel vom BC337 bleiben alle drei Widerstände gleich. Die Pinfolge am Datenblatt des konkreten Transistors prüfen.

| Bauteil | Anschluss |
|---|---|
| Q1, [BC337](https://www.onsemi.com/pdf/datasheet/bc337-fsc-d.pdf) oder [BC547](https://www.onsemi.com/pdf/datasheet/bc550-d.pdf) (NPN) | Emitter (E) an ESP-GND, Kollektor (C) an die LED-Kathode, Basis (B) an den Verbindungspunkt von R1 und R2 |
| R1, 2,2 kΩ | Zwischen IR-Ausgang des ESP und Basis von Q1 |
| R2, 10 kΩ | Zwischen Basis und Emitter von Q1, hält die LED beim Start aus |
| R3, 220 Ω | Zwischen 3V3 am ESP und LED-Anode |

Bei angenommenen 1,2 V an der LED und 0,1 V am Transistor ergeben sich rund **9,1 mA** LED-Impulsstrom aus `(3,3 V − 1,2 V − 0,1 V) / 220 Ω`. Der GPIO liefert dabei über R1 rund **1,2 mA** bei 0,7 V an der Basis. Davon fließen etwa 1,1 mA in die Basis und 0,07 mA über R2 ab.

Die Stromwerte beider Varianten sind Rechenbeispiele. Wie weit das Signal reicht, hängt auch von der LED und ihrer Ausrichtung ab. Den LED-Vorwiderstand erst verkleinern, wenn die Grenzwerte der LED bekannt sind.

## 4. In ESPHome installieren

1. Die Gerätedatei des gewählten Boards direkt in das ESPHome-Konfigurationsverzeichnis kopieren, im Home-Assistant-Add-on üblicherweise `/config/esphome/`. Zusätzlich dort den Unterordner `packages` anlegen und [p510-ir.yaml](packages/p510-ir.yaml) unter `packages/p510-ir.yaml` ablegen. Der relative Pfad ist Teil der Konfiguration.
2. Die fehlenden Werte aus [secrets.yaml.example](secrets.yaml.example) in der lokalen `secrets.yaml` neben der Gerätedatei ergänzen. Vorhandene WLAN-Einträge beibehalten. Für das gewählte Board einen eigenen Base64-Schlüssel aus 32 Zufallsbytes mit dem [ESPHome-Schlüsselgenerator](https://esphome.io/components/api/#configuration-variables) erzeugen. Die [verschlüsselten ESPHome-Updates](https://esphome.io/components/ota/esphome/#encryption) verwenden denselben Schlüssel wie die API. Den Schlüssel privat aufbewahren.
3. Im [ESPHome Device Builder](https://esphome.io/install/getting-started/) die Gerätedatei validieren und die erste Installation per USB durchführen. Für die verwendete OTA-Verschlüsselung ist ESPHome ab 2026.9 vorgesehen.
4. In Home Assistant unter **Einstellungen → Geräte & Dienste → ESPHome** das erkannte Gerät hinzufügen. Bei der Abfrage den Schlüssel des Boards verwenden. Auf der Geräteseite die Taste **OK** suchen.

Alternativ lässt sich der XIAO aus dem Verzeichnis mit der Gerätedatei per CLI prüfen und installieren. Für die anderen Boards den jeweiligen Dateinamen aus der Tabelle verwenden.

```sh
esphome config p510-xiao-esp32c3.yaml
esphome compile p510-xiao-esp32c3.yaml
esphome run p510-xiao-esp32c3.yaml
```

Wer einen bereits eingerichteten ESP nutzt, kann den Abschnitt `remote_transmitter` und den Eintrag unter `packages` aus der passenden Gerätedatei übernehmen. Bestehende Abschnitte zusammenführen. Die Tasten erwarten einen Sender mit der ID `p510_tx`.

## 5. OK im Startdialog testen

Sobald die P510 das Fernbedienungssymbol anzeigt, die LED aus etwa 10 bis 20 cm auf die Front der Box richten und in Home Assistant **OK einmal drücken**. Das [M-net-Handbuch, Abschnitt 5.3](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=8) beschreibt diese Taste für die automatische Erkennung. Die Reaktion der konkreten Box im Kopplungsdialog ist noch zu prüfen.

| Beobachtung | Nächster Schritt |
|---|---|
| Der Dialog reagiert | Mit Hoch, Runter und Zurück testen. Die Reichweite schrittweise erhöhen. |
| Keine sichtbare Reaktion | LED-Polung, GPIO, freien Sichtweg und kurze Entfernung prüfen. Bei Variante B auch die Transistor-Pinfolge kontrollieren. Die Taste in Home Assistant hat keine Rückmeldung vom Empfänger. |
| Elektrisches Signal prüfen | Bei geeigneten 3,3-V-Eingängen den Logic Analyzer an ESP-GND und direkt an den GPIO anschließen, beim XIAO an D1 vor dem Widerstand. Mit 2 MHz im Tastendruck nach Impulsgruppen mit etwa 27,8 µs Trägerperiode suchen. Damit prüft man den Ausgang des ESP. |
| Eine angelernte Taste reagiert nur einmal | Zweimal direkt aus ESPHome testen. RC-5 wechselt ein Toggle-Bit bei jedem neuen Tastendruck. Eine gespeicherte IR-Aufnahme kann dasselbe Bit wiederholen. |

### Optional für den SwitchBot Hub Mini

Erst den direkten Test an der P510 durchführen. Dann in der SwitchBot-App am Hub Mini über **Fernbedienung hinzufügen → Tasten lernen** oder **Andere** eine Taste anlegen. Die LED auf den Hub richten, in Home Assistant **OK** auslösen und die gelernte Taste an der Box testen. Bei Erfolg lässt sich die Fernbedienung über **Geräte verwalten → + → Vorhandene Geräte importieren** auf die Universal Remote übertragen. Das Zusammenspiel mit dieser Box ist noch ungetestet.

[SwitchBot-Anleitung zum Anlernen](https://support.switch-bot.com/hc/de/articles/360038240833) · [Import auf die Universal Remote](https://support.switch-bot.com/hc/de/articles/24550580107927)

## Prüfstand

Alle drei Konfigurationen wurden mit **ESPHome 2026.12.2** und lokalen Testzugangsdaten validiert und vollständig kompiliert. Für jedes Board wurden alle 41 Tasten im generierten C++ mit der [Ocilion-Tabelle](https://ocilion.com/assets/files/RC5-Codes_RG_1_0_de.pdf#page=2) abgeglichen. Der Softwaretest prüfte pro Board 82 RC-5-Rahmen, je zwei Toggle-Zustände pro Taste.

Für einen Vergleich am Logic Analyzer ergeben sich bei **OK** die 14-Bit-Rahmen `0x2297` und `0x2A97` inklusive Start- und Toggle-Bit, höchstwertiges Bit zuerst. In der YAML bleibt der Befehl in beiden Fällen `0x57`. Tatsächliches Timing, Reichweite und Reaktion der Box wurden noch nicht am Gerät gemessen.
