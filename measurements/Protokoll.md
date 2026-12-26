# Messprotokoll für die P510

[microSD-Slot](../docs/microsd.md) · [UART](../docs/uart.md) · [Rückseite](P510_UART_Rueckseite.pdf) · [Oberseite](P510_UART_Messblatt.pdf) · [PulseView für UART](../docs/pulseview.md) · [Auswertung des Bootlogs](../docs/boot.md)

Eine Kopie unter `private/` anlegen. Leere Felder bedeuten „noch nicht gemessen“. Vor dem Teilen alle personenbezogenen Angaben, Gerätekennungen, MAC-Adressen, Zugangsdaten und Barcodes entfernen.

## Aufbau

| Angabe | Wert |
|---|---|
| Datum | |
| Modell und Hardwarestand | |
| Platinenaufdruck | |
| Firmwareversion, falls bekannt | |
| Messgerät und Bezugspunkt | |
| Eigenwiderstand der Messleitungen | |
| microSD vorhanden, Typ und Kapazität | |
| Kaltstart oder Neustart | |

## microSD-Slot

Die Buchstaben A bis I gelten nur für das [Slotfoto](../images/P510_microSD_Messhilfe.png). Alle Kabel abziehen und die Spannungsfreiheit prüfen. Die Widerstandswerte mit der [Messanleitung](../docs/microsd.md) vergleichen. Erst nach der Durchgangsprüfung auf Spannungsmessung umstellen und die Pegel prüfen.

| Prüfung | Messwert bzw. bestätigter Punkt |
|---|---|
| TP24 gegen Metalllasche / gegen Lötstelle D (Ω) | |
| TP24 gegen A ohne / mit Karte (Ω) | |
| CLK am passiven Adapter (Pin 5) gegen Lötstelle … (Ω) | |
| CMD am passiven Adapter (Pin 3) gegen Lötstelle … (Ω) | |
| Spannungsverlauf CLK / CMD, jeweils Min. und Max. (V) | |
| Massepunkt und Eingangsschwellen des Analyzers | |

Für beide Versuche die Zeit ab Aufnahmestart notieren. Als Startwerte für den Decoder `SD card (SD mode)` sind D0 = CLK und D1 = CMD vorgesehen, am Gerät 12 MHz, 100 M Samples und kein Trigger.

| Kaltstart | Ohne Karte | Mit Karte |
|---|---|---|
| Slot direkt oder über Zwischenadapter | | |
| Abtastrate, Samplezahl und Trigger | | |
| Einschalten nach Aufnahmestart (s) | | |
| Erster Takt (s) und Frequenz (kHz) | | |
| Erste Befehle und Antworten | | |
| CMD17 oder CMD18, Zeitpunkt und Argument | | |
| Lokale Datei unter `private/` | | |

## UART an der spannungsfreien Platine

Kabel abziehen und Spannungsfreiheit prüfen. D1 ist die oberste eckige Öffnung der schwarzen Buchse, wenn die Anschlussleiste oben liegt.

| Widerstand in Ω | D1 | D2 | D3 | D4 |
|---|---|---|---|---|
| Bestätigter DC-Minuspol | | | | |
| TP24 | | | | |
| TP23 | | | | |
| TP22 | | | | |

## Gleichspannung und Signalverlauf an Buchse D

Multimeter auf V⎓ umschalten. Gegen bestätigte Platinenmasse messen. Die ersten beiden Spannungsspalten enthalten Multimeteranzeigen. Minimum, Maximum und Pulsbreite am Oszilloskop ermitteln.

| Buchse | DC beim Start (V) | DC in Ruhe (V) | Min. / Max. (V) | Kürzester wiederkehrender Puls (µs) |
|---|---|---|---|---|
| D1 | | | | |
| D2 | | | | |
| D3 | | | | |
| D4 | | | | |

## UART mit PulseView und Logic Analyzer

Die folgenden Bezeichnungen D0 bis D2 beziehen sich auf die Software. Die tatsächliche Verkabelung in Spalte 2 eintragen. Nur geprüfte Signale anschließen. Masse, Versorgung und offene Kontakte getrennt kennzeichnen.

| Eingang | Buchsenkontakt oder Testpunkt | Name der Spur | Erste Aktivität (s) | Beobachtung |
|---|---|---|---|---|
| GND | | — | — | |
| CH0 / D0 | | | | |
| CH1 / D1 | | | | |
| CH2 / D2 | | | | |

| Parameter | Vorschlag für die erste Aufnahme | Tatsächlicher Wert |
|---|---|---|
| Analyzer und Treiber | 8 Kanäle, 24 MHz, `fx2lafw` bei kompatiblem FX2 | |
| Zulässige Eingangsspannung, Low- und High-Schwelle | Am konkreten Gerät prüfen | |
| Abtastrate / Samples / Dauer | 2 MHz / 20 M / 10 s | |
| Trigger | Aus | |
| Decoder TX / RX | Aktive Spur / frei | |
| Baudrate und Format | 115200, 8N1, LSB zuerst, nicht invertiert, ASCII | |
| Bitzeit | 8,68 µs bei 115200 Baud | |
| Lokale Aufnahme | `private/p510-kaltstart-01.sr` | |
| Zweiter Kaltstart | Gleiche Verkabelung und Parameter | |

## Auswertung

- Welche Verbindungen und welche Logikpegel sind durch Messungen belegt?
- Mit welchen Empfangsparametern ist Text wiederholt lesbar?
- Welche Meldungen erscheinen vor der ersten Kernelmeldung?
- Welche Beobachtung ordnet das Medium dem externen Slot zu?
- Woran lässt sich die Herkunft des laufenden Kernels erkennen?
- Welche Fragen bleiben offen?
