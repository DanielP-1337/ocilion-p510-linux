# Kaltstart mit PulseView aufnehmen

[Übersicht](../README.md) · [Multimeter und Oszilloskop](uart.md) · [Kurzblatt für die Werkbank](../measurements/P510_PulseView.pdf) · [Messprotokoll](../measurements/Protokoll.md)

**Ziel** ist eine lesbare, wiederholbare Startausgabe der P510 über die Buchse D. Der USB-Logic-Analyzer hat acht Kanäle und unterstützt bis zu 24 MHz. Für den ersten Versuch reichen **2 MHz, 20 Millionen Samples, kein Trigger**. Die Pinbelegung, der Logikpegel und die Baudrate der P510 sind noch offen.

## 1. Vor dem Anschließen

Zuerst die [Messfolge A bis D](uart.md) durchführen. Zwei Angaben des konkreten Analyzers sind wichtig. Der gesamte Spannungsverlauf muss im erlaubten Eingangsbereich liegen. Außerdem muss der Eingang die gemessenen Low- und High-Pegel zuverlässig unterscheiden können.

| Beobachtung | Entscheidung für diesen Versuch |
|---|---|
| Masse oder Signalspannung unklar, negative Spannung oder mindestens 5 V | Leitung frei lassen und zuerst den Spannungsverlauf klären. |
| High bei etwa 1,8 V | Nur mit ausdrücklich passendem Eingang oder geeignetem Pegelwandler in Richtung Analyzer messen. |
| High bei etwa 3,3 V | Direkt anschließen, wenn der konkrete Eingang für den gemessenen Bereich und beide Logikpegel geeignet ist. |
| Als Versorgung identifizierter Kontakt | Frei lassen. Keine Versorgung vom Analyzer zur Box führen. |

Beim [MCU123 mit FX2 und 74HC245](https://sigrok.org/wiki/MCU123_Saleae_Logic_clone) nennt sigrok für Low höchstens 0,8 V und für High mindestens 2,0 V. Damit liegt 1,8 V außerhalb des garantierten High-Bereichs dieses Beispiels. Die Aufschrift „8 CH / 24 MHz“ allein bestimmt weder die Eingangsschaltung noch ihre Grenzwerte.

## 2. Kontakte und Kanäle zuordnen

[![Unterseite der P510 mit den vier Buchsenkontakten und den drei Testpunkten](../images/uart-back.png)](../measurements/P510_UART_Rueckseite.pdf)

**D1 bis D4 im Foto** bezeichnen die vier eckigen Öffnungen der schwarzen Buchse von oben nach unten. **D0 bis D7 in PulseView** sind bei `fx2lafw` die Namen der Messkanäle. Die Nummern sind unabhängig voneinander. Die Zuordnung vor dem Start in der [Vorlage](../measurements/Protokoll.md) eintragen und die aktiven Spuren beispielsweise in `Buchse_D3` umbenennen, wenn dort tatsächlich D3 angeschlossen ist.

| Analyzer | Verbindung zur ausgeschalteten, vom Netzteil getrennten P510 |
|---|---|
| GND | Kurze Masseleitung an bestätigte Platinenmasse |
| CH0 / D0 | Erster geprüfter Signalkandidat |
| CH1 / D1 | Zweiter geprüfter Signalkandidat, falls vorhanden |
| CH2 / D2 | Dritter geprüfter Signalkandidat, falls vorhanden |
| Übrige Eingänge | Frei lassen und in PulseView ausblenden |

1. HDMI, LAN und weitere USB-Verbindungen an der Box trennen. Den ersten Vergleich ohne microSD durchführen. Der Analyzer erhält seine Versorgung über USB vom Rechner.
2. Gemeinsamen Massebezug vorab prüfen. Ein Notebook im Akkubetrieb ohne Dock oder externen Monitor kann zusätzliche [Massepfade](https://www.saleae.com/support/specifications-hardware/product-comparison-and-selection/safety-and-warranty) vermeiden. Bei unklarer Potentialdifferenz nicht verbinden.
3. Zuerst GND, dann die geprüften Eingänge verbinden. Kurze isolierte Messleitungen verwenden. Ein bereits zugeordneter Testpunkt kann den zugehörigen Buchsenkontakt ersetzen. Keine Kontakte brücken. Vor dem Umstecken die Box wieder vom Netzteil trennen.

## 3. Aufnahme einstellen und starten

In der [Geräteauswahl von PulseView](https://sigrok.org/doc/pulseview/unstable/manual.html) den angeschlossenen Analyzer auswählen. Bei einem kompatiblen Cypress-FX2-Gerät gegebenenfalls den Treiber [fx2lafw](https://sigrok.org/wiki/Fx2lafw) und USB auswählen, nach Geräten suchen und den Treffer verbinden. Prüfen, dass das reale Gerät ausgewählt ist. Die Beschriftung der Bedienelemente kann je nach Version abweichen.

| Einstellung | Erster Versuch |
|---|---|
| Aktive Spuren | Nur die tatsächlich verbundenen Signale |
| Abtastrate / Sample rate | **2 MHz** bzw. 2 MSa/s |
| Anzahl / Samples | **20 M** bzw. 20 000 000 |
| Aufnahmedauer | **10 s** ab Start der Aufnahme, einschließlich der Zeit vor dem Einschalten |
| Trigger | Auf allen Kanälen aus |

1. **Run** anklicken. Sobald die Aufnahme läuft, die Box über ihr Netzteil einschalten. Bei einer Aufnahme ohne Trigger zählt die Zeit sofort.
2. Bis zum Ende aufzeichnen. Die Aufnahme als sigrok-Sitzung unter `private/p510-kaltstart-01.sr` speichern. Den Ordner bei Bedarf lokal im Projekt anlegen.
3. Auf die gesamte Aufnahme zoomen und nach wiederkehrenden Impulsgruppen suchen. Für jede aktive Spur die Zuordnung zur Buchse festhalten. Falls die Ausgabe nach zehn Sekunden noch läuft, bei 2 MHz beispielsweise 60 Millionen Samples für 30 Sekunden wählen, sofern verfügbar.

## 4. UART dekodieren

Über **Protokolldecoder hinzufügen** den Decoder [UART](https://sigrok.org/wiki/Protocol_decoder:Uart) wählen. Die automatische Kanalzuordnung prüfen. Auf den Namen des Decoders klicken, um die Optionen zu ändern.

| Option | Startwert |
|---|---|
| TX | Eine Spur mit Aktivität beim Booten, aus Sicht der Box |
| RX | Unbelegt, eine automatische Zuordnung lösen |
| Baud rate | **115200** |
| Data bits / Parity / Stop bits | **8 / none / 1** (8N1) |
| Bit order | `lsb-first` |
| Invert TX | `no` |
| Sample point | 50 %, falls angeboten |
| Data format | `ascii` für Text, bei Bedarf `hex` |

**TX bezeichnet hier nur die Zuordnung im Decoder.** Der Analyzer hört passiv mit. Die [EKT-Anleitung](https://developers.ekt-digital.com/development/connection/) nennt 115200 Baud, 8N1 und keine Flusssteuerung für ein anderes Gerät. In PulseView ist dafür keine Flusssteuerung einzurichten.

Für jede weitere aktive Spur den TX-Kanal im Decoder wechseln oder einen weiteren UART-Decoder hinzufügen. Die Rohaufnahme lässt sich mit anderen Parametern erneut auswerten, ohne die Box neu zu starten.

## 5. Zeitabstände auswerten

Bei normaler UART liegt die Leitung in Ruhe auf High. Ein Startbit beginnt mit einer fallenden Flanke. Mit den Zeitmarken mehrere kurze Pulse vergleichen. Ein Puls kann mehrere Bitzeiten umfassen. Bei 2 MHz beträgt der Abstand zweier Abtastungen 0,5 µs. Für 115200 Baud sind das etwa 17 Abtastwerte pro Bit.

| Baud | Zeit pro Bit | Abtastwerte pro Bit bei 2 MHz |
|---:|---:|---:|
| 9600 | 104,17 µs | 208,3 |
| 57600 | 17,36 µs | 34,7 |
| 115200 | 8,68 µs | 17,4 |
| 230400 | 4,34 µs | 8,7 |
| 921600 | 1,09 µs | 2,2 |

| Beobachtung | Nächster Schritt |
|---|---|
| Keine Flanken | Aufnahmezeitpunkt, Masse, Kanalzuordnung und Eingangsschwellen prüfen. Ein konstantes Signal lässt die Pin-Funktion offen. |
| Impulse, aber unlesbarer Text | Spur, Bitzeit und 8N1 prüfen. Bei erkennbar invertiertem Ruhepegel probeweise `Invert TX` ändern. Auch ein anderes Protokoll ist möglich. |
| Pulse um 1 µs | Für einen Test mit 921600 Baud erneut mit z. B. 12 MHz aufnehmen. 20 Millionen Samples reichen dann nur für etwa 1,67 s. |
| Wiederholt lesbarer Starttext | Kontakt, Pegel, Baudrate und Zeitpunkt dokumentieren. Mit einem zweiten Kaltstart bestätigen. RX und Versorgung bleiben ohne eigenen Nachweis offen. |

Der erste Mitschnitt dient als Referenz für die [Frage nach dem microSD-Start](boot.md). Die Rohdaten `.sr` und eine eventuell erzeugte `.pvs`-Datei mit den PulseView-Einstellungen lokal aufbewahren. Bootmeldungen können Gerätekennungen und Zugangsdaten enthalten. Nur geprüfte, anonymisierte Auszüge veröffentlichen.
