# UART beim Kaltstart mit PulseView aufnehmen

[Übersicht](../README.md) · [Multimeter und Oszilloskop](uart.md) · [P510_UART.pvs](../pulseview/P510_UART.pvs) · [Kurzblatt für die Werkbank](../measurements/P510_PulseView.pdf) · [Messprotokoll](../measurements/Protokoll.md)

Für die [Messung am microSD-Slot](microsd.md) gibt es eine eigene Vorlage. Sie ordnet D0 und D1 den Signalen CLK und CMD zu. Hier geht es um TP23 und TP22.

**Ziel** ist eine lesbare, wiederholbare Startausgabe der P510 über die Buchse D. Der USB-Logic-Analyzer hat acht Kanäle und unterstützt bis zu 24 MHz. Für den ersten Versuch reichen **2 MHz, 20 Millionen Samples, kein Trigger**. Die [erste Messung](../measurements/01-multimeter.md) ergab Masse an TP24 und jeweils konstant 3,29 V am Multimeter für TP23 und TP22. Der tatsächliche Signalverlauf, das Protokoll und die Baudrate sind noch offen.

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

**D1 bis D4 im Foto** bezeichnen die vier eckigen Öffnungen der schwarzen Buchse von oben nach unten. **D0 bis D7 in PulseView** sind bei `fx2lafw` die Namen der Messkanäle. Die Nummern sind unabhängig voneinander. Die Zuordnung vor dem Start im [Messprotokoll](../measurements/Protokoll.md) eintragen und für die Vorlage die ursprünglichen Kanalnamen beibehalten.

Für die untersuchte P510 ist nach der Pegelprüfung folgende Zuordnung vorgesehen. Die Box zum Anschließen vom Netzteil trennen.

| Analyzer | Testpunkt | Entsprechende Kontakte auf der Platine |
|---|---|---|
| GND | TP24 | D1, D4, C1 und C4 (Masse) |
| CH0 / D0 | TP23 | D2 und C2 |
| CH1 / D1 | TP22 | D3 und C3 |
| CH2 bis CH7 | Frei lassen | — |

Nach dem Laden der Vorlage den Decoder `UART D2` entfernen und den Analyzer-Kanal D2 deaktivieren. Der Buchsenkontakt D2 wird weiterhin über CH0 erfasst.

1. HDMI, LAN und weitere USB-Verbindungen an der Box trennen. Den ersten Vergleich ohne microSD durchführen. Der Analyzer erhält seine Versorgung über USB vom Rechner.
2. Gemeinsamen Massebezug vorab prüfen. Ein Notebook im Akkubetrieb ohne Dock oder externen Monitor kann zusätzliche [Massepfade](https://www.saleae.com/support/specifications-hardware/product-comparison-and-selection/safety-and-warranty) vermeiden. Bei unklarer Potentialdifferenz nicht verbinden.
3. Zuerst GND, dann die geprüften Eingänge verbinden. Kurze isolierte Messleitungen verwenden. Ein bereits zugeordneter Testpunkt kann den zugehörigen Buchsenkontakt ersetzen. Keine Kontakte brücken. Vor dem Umstecken die Box wieder vom Netzteil trennen.

## 3. Vorlage laden und Aufnahme starten

1. [P510_UART.pvs herunterladen](https://raw.githubusercontent.com/DanielP-1337/ocilion-p510-linux/main/pulseview/P510_UART.pvs). Zeigt der Browser Text an, die Datei mit der Endung `.pvs` speichern. Im geklonten Repo liegt sie unter `pulseview/P510_UART.pvs`.
2. In einer neuen [PulseView-Sitzung](https://sigrok.org/doc/pulseview/unstable/manual.html) den USB-Analyzer auswählen. Bei kompatiblen FX2-Geräten über [fx2lafw](https://sigrok.org/wiki/Fx2lafw) und USB suchen und verbinden. Prüfen, dass die Kanäle **D0 bis D7** heißen. Bei abweichenden Namen die Decoder nach Abschnitt 4 manuell einrichten.
3. Am Pfeil neben **Öffnen** den Eintrag **Konfiguration der Analysesitzung laden…** (*Restore Session Setup…*) wählen und die Vorlage **einmal** laden. Wiederholtes Laden in derselben Sitzung kann weitere Decoder hinzufügen.
4. Die drei Spuren **UART D0**, **UART D1** und **UART D2** prüfen. Jede wertet genau ihren eigenen Eingang als TX aus. RX bleibt jeweils frei. D3 bis D7 sind deaktiviert. Bei weniger als drei Signalen die ungenutzten Decoder entfernen und die zugehörigen Eingänge deaktivieren.

**Am Gerät separat einstellen.** [PulseView 0.4.2](https://github.com/sigrokproject/pulseview/blob/pulseview-0.4.2/pv/session.cpp#L195-L272) übernimmt Abtastrate, Samplezahl und Trigger nicht aus der `.pvs`. Die Vorlage enthält auch keine Messdaten.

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

Mit der Vorlage genügt ein Klick auf den jeweiligen Decodernamen, um die Einstellungen zu prüfen. Für die manuelle Einrichtung pro aktiver Spur über **Protokolldecoder hinzufügen** einen [UART-Decoder](https://sigrok.org/wiki/Protocol_decoder:Uart) anlegen und die automatische Kanalzuordnung prüfen.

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

Die Rohaufnahme lässt sich mit anderen Parametern erneut auswerten, ohne die Box neu zu starten. Beim Öffnen einer `.sr` lädt PulseView die gleichnamige `.pvs` im selben Ordner automatisch, etwa `private/p510-kaltstart-01.sr` und `private/p510-kaltstart-01.pvs`.

**Funktionstest der Vorlage.** PulseView 0.4.2 mit libsigrokdecode 0.5.3 hat drei unterschiedliche synthetische UART-Texte auf D0, D1 und D2 korrekt dekodiert. Getestet wurden das explizite Laden und die automatische Zuordnung über den Dateinamen. Auch bei 20 Millionen Samples mit 2 MHz waren die Testtexte am Anfang, in der Mitte und am Ende der zehn Sekunden lesbar. Die Belegung und die Baudrate der echten Box sind weiterhin offen.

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

Der erste Mitschnitt dient als Referenz für die [Frage nach dem microSD-Start](boot.md). Bei Meldungen zur Signaturprüfung festhalten, **welches Image** die Box prüft und **von welchem Medium** es stammt. Eine Prüfung des Bootloaders allein lässt offen, ob die Box auch eine Signatur für den Kernel verlangt. Fehlende UART-Ausgabe erlaubt keine Aussage über Secure Boot.

Die Rohdaten und persönliche Sitzungseinstellungen unter `private/` speichern. Bootmeldungen können Gerätekennungen und Zugangsdaten enthalten. Nur geprüfte, anonymisierte Auszüge veröffentlichen.

## Optional unter Windows mit festen Aufnahmeparametern starten

Das Beispiel mit [sigrok-cli](https://sigrok.org/wiki/Sigrok-cli) erfasst TP23 über D0 und TP22 über D1 nach der Pegelprüfung. Voraussetzung sind ein kompatibles `fx2lafw`-Gerät, `sigrok-cli.exe` und `pulseview.exe` im Suchpfad. PulseView vorher schließen, damit der USB-Analyzer frei ist. Die Box bleibt zunächst aus.

Im Stammordner des geklonten Repos mit Windows PowerShell 5.1 ausführen. Die Box einschalten, sobald die Aufnahme läuft. Nach der Aufnahme öffnet PulseView den Mitschnitt mit einer lokalen Kopie der Vorlage.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $setup = (Resolve-Path -LiteralPath '.\pulseview\P510_UART.pvs').Path
    $dir = New-Item -ItemType Directory -Force -Path '.\private'
    $base = Join-Path $dir.FullName ('p510-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
    & sigrok-cli.exe -d fx2lafw -c samplerate=2000000 -C 'D0,D1' --samples 20000000 -o "$base.sr"
    if ($LASTEXITCODE -ne 0 -or !(Test-Path -LiteralPath "$base.sr")) {
        throw 'Aufnahme fehlgeschlagen. USB-Gerät und Treiber prüfen.'
    }
    Copy-Item -LiteralPath $setup -Destination "$base.pvs"
    & pulseview.exe -i "$base.sr"
}
```

Die Aufnahme enthält nur D0 und D1. Falls PulseView für `UART D2` eine fehlende Kanalzuordnung meldet, den ungenutzten dritten Decoder entfernen. Für eine spätere Messung mit drei geprüften Signalen lässt sich die Kanalliste wieder auf `-C 'D0,D1,D2'` erweitern.
