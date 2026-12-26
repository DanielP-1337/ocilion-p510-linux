# microSD beim Kaltstart der P510 messen

[Übersicht](../README.md) · [Messbild](../images/P510_microSD_Messhilfe.png) · [PulseView-Vorlage](../pulseview/P510_microSD.pvs) · [Synthetische Demo](../pulseview/examples/P510_microSD_Demo.sr) · [Messprotokoll](../measurements/Protokoll.md) · [Bootnachweis](boot.md)

**Wann spricht die P510 die Karte an?** Für den ersten Versuch genügen Masse, Takt (CLK) und die gemeinsame Befehls- und Antwortleitung (CMD). Vergleiche zwei Kaltstarts und notiere, wann die ersten Befehle und Antworten erscheinen. Dafür ist kein Linux-Image erforderlich.

> [!IMPORTANT]
> Auf der Platine `DIN4805vOCL` ist [TP24 als Masse bestätigt](../measurements/01-multimeter.md). **E für CLK und G für CMD sind Vermutungen.** Die Zuordnung der Lötstellen A bis I und die Signalpegel am Slot müssen noch am Gerät überprüft werden. Die Beispielaufnahme wurde künstlich erzeugt.

## 1. PulseView ohne Box ausprobieren

1. Im geklonten Repo unter `pulseview/examples/` die Datei **P510_microSD_Demo.sr** öffnen. Für den Einzel-Download [Aufnahme (.sr)](https://raw.githubusercontent.com/DanielP-1337/ocilion-p510-linux/main/pulseview/examples/P510_microSD_Demo.sr) und [zugehörige Konfiguration (.pvs)](https://raw.githubusercontent.com/DanielP-1337/ocilion-p510-linux/main/pulseview/examples/P510_microSD_Demo.pvs) unter gleichem Basisnamen im selben Ordner speichern. Bei der Konfiguration auf die Endung `.pvs` achten.
2. [PulseView](https://sigrok.org/doc/pulseview/unstable/manual.html) lädt die gleichnamige Konfiguration automatisch. Falls die Decoderspur fehlt, am Pfeil neben **Öffnen** die Option **Konfiguration der Analysesitzung laden…** (*Restore Session Setup…*) wählen und die `.pvs` einmal laden.
3. Auf die gesamte Aufnahme zoomen und die Zeile **Commands** prüfen. Die Demo zeigt bei 12 MSa/s einen Takt von 400 kHz. Auf **CMD0** folgt **CMD8 → R7**, danach **CMD55 → R1** und **ACMD41 → R3**.

Die Demo-Konfiguration ist eine bytegleiche Kopie der [Vorlage für die Messung](../pulseview/P510_microSD.pvs). PulseView 0.4.2 mit libsigrokdecode 0.5.3 unter Linux hat beim automatischen und manuellen Laden alle vier Befehle und drei Antworten erkannt. Dieser Test prüft die Software. Ein Mitschnitt von der P510 steht aus.

## 2. Die Kontakte im Foto finden

Lege die Platine mit HDMI und USB nach oben. Der Einschub liegt links. Direkt rechts am Metallgehäuse liegen neun kleine Lötstellen. **A bis I** bezeichnen sie von oben nach unten. Die Zahlen in der Kartenskizze gelten für die Kontaktseite der microSD-Karte.

[![Die neun Lötstellen rechts am Slot mit den vermuteten Signalen, der Massepunkt TP24 auf der Rückseite und die genormten Kontakte der Karte](../images/P510_microSD_Messhilfe.png)](../images/P510_microSD_Messhilfe.png)

| Analyzer | Signal | Kontakt der Karte | Wo prüfen? |
|---|---|---|---|
| GND | VSS | 6 | TP24 ist bestätigt. Die nahe Metalllasche nur bei direktem Durchgang zu TP24 nutzen. |
| CH0 / D0 | CLK | 5 | Vermutlich **E**, fünfte Lötstelle von oben |
| CH1 / D1 | CMD | 3 | Vermutlich **G**, siebte Lötstelle von oben |
| Frei lassen | VDD | 4 | Vermutlich **F**, zwischen E und G. Keine Spannung einspeisen. |
| Für diesen Versuch frei lassen | DAT0 | 7 | Vermutlich **C**. Für Befehle und Antworten reichen CLK und CMD. |

Die [Kartenbelegung bei Kingston, Abbildung 1 und Tabelle 2](https://www.kingston.com/datasheets/SDCIT-specsheet-64gb_vn.pdf?_=v1#page=3) beschreibt acht Kontakte. Die Zeichnungen von [KDRR SD-TF21-406-S304](https://www.kdrr.tw/uploads/soft/20210825/2-210R51016145c.pdf) und [TF03-TD9P](https://cdn.icstop.com/upload/pdfs/fd/ff/fdff7c2321dcaa8614925685a439faed.pdf) zeigen zusätzlich einen Schalter zur Kartenerkennung. Daraus ergibt sich die im Foto vermutete Reihenfolge. Der tatsächliche Buchsentyp ist auf dem Foto nicht ablesbar.

**D0 und D1 sind hier die Kanalnamen des Analyzers.** Die Buchstaben A bis I gelten nur für das Slotfoto. Die [UART-Messung an der vierpoligen Buchse](pulseview.md) verwendet andere Messpunkte und eine eigene Konfiguration.

## 3. Durchgang und Pegel prüfen

Netzteil, HDMI, Netzwerk, USB und Analyzer abziehen. Spannungsfreiheit prüfen. Widerstände und Durchgang ausschließlich an der spannungsfreien Platine messen. Zuerst den Widerstand der kurzgeschlossenen Messspitzen als Referenz notieren.

| Messung | Erwartung bei passender Buchse |
|---|---|
| TP24 gegen die markierte Metalllasche | Nahe am Widerstand der Messleitungen, falls die Lasche auf Masse liegt |
| TP24 gegen Lötstelle D | Dauerhaft nahe am Widerstand der Messleitungen |
| TP24 gegen A, ohne Karte | Schalter vermutlich offen |
| TP24 gegen A, mit Karte | Schalter vermutlich geschlossen |

Diese Prüfungen helfen bei der Orientierung. **CLK und CMD einzeln verifizieren.** Bei einem Widerspruch die vermutete Reihenfolge verwerfen.

1. Einen [passiven microSD-Zwischenadapter](https://learn.sparkfun.com/tutorials/microsd-sniffer-hookup-guide) mit beschrifteten, direkt durchverbundenen Kontakten ohne Speicherkarte in die stromlose Box stecken.
2. Eine Prüfspitze an CLK des Adapters halten, mit der anderen die Lötstellen A bis I einzeln prüfen. Den Punkt mit direktem Durchgang notieren. Für CMD wiederholen.
3. Bei unklarer Zuordnung die beschrifteten Kontakte des Zwischenadapters zum Messen verwenden. Die Karte kommt dann in den Adapter.

Vor dem Einschalten den Durchgangsprüfer entfernen. Den Spannungsverlauf an den identifizierten Leitungen mit einem Oszilloskop gegen bestätigte Masse prüfen. Die **3,29 V an TP22 und TP23** sagen nichts über die Pegel am Kartenschacht aus. Die gemessenen Minima und Maxima sowie die Logikpegel mit den Grenzen des konkreten Analyzers vergleichen. Beispielsweise garantiert der [HCTEST0006](https://sigrok.org/wiki/Hobby_Components_HCTEST0006) High erst ab 2,0 V. [SD-Signale mit 1,8 V](https://www.sdcard.org/developers/sd-standard-overview/low-voltage-signaling/) können damit unerkannt bleiben.

Die Box zum Verdrahten wieder stromlos machen. Gemeinsames Massepotenzial prüfen, GND zuerst anschließen und nur die beiden geprüften Eingänge verbinden. Kurze isolierte Drähte verwenden, gegen Zug sichern und auf Lötbrücken prüfen. Breite Greifklemmen können benachbarte Lötstellen kurzschließen.

## 4. Zwei Kaltstarts aufnehmen

[M-net, Seite 6](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=6) sieht den Slot für Servicezwecke vor und warnt vor möglichen Betriebsstörungen. Für den Vergleich eine entbehrliche, leere Karte verwenden.

In einer **neuen Sitzung** den USB-Analyzer auswählen, bei kompatiblen FX2-Geräten über `fx2lafw`. Die [P510_microSD.pvs herunterladen](https://raw.githubusercontent.com/DanielP-1337/ocilion-p510-linux/main/pulseview/P510_microSD.pvs) und über **Restore Session Setup…** laden. Bei anders benannten Kanälen die Zuordnung manuell vornehmen.

| Einstellung | Wert | Wo einstellen? |
|---|---|---|
| Aktive Eingänge | D0 und D1 | Vorlage |
| [Decoder](https://sigrok.org/wiki/Protocol_decoders) | **SD card (SD mode)** (`sdcard_sd`) | Vorlage |
| Zuordnung | **CMD = D1**, **CLK = D0**, DAT0–DAT3 unbelegt | Vorlage |
| Abtastrate | **12 MHz** (12 MSa/s) | Am Gerät |
| Aufnahmelänge | **100 M** Samples, ca. **8,33 s** | Am Gerät |
| Trigger | Auf allen Kanälen aus | Am Gerät |

1. **Ohne Karte** auf **Run** klicken und die Box unmittelbar danach einschalten. Das Zeitfenster läuft ab **Run**. Die Sitzung lokal als `private/ohne_Karte.sr` speichern.
2. Die Box stromlos machen, die leere Karte einsetzen und mit denselben Parametern erneut aufnehmen. Als `private/mit_Karte.sr` speichern.
3. Bei beiden Aufnahmen auf die ersten zusammenhängenden Taktimpulse von D0 zoomen und die zugehörigen Befehle und Antworten auf D1 vergleichen. Die Zeiten im [Messprotokoll](../measurements/Protokoll.md) auf den Aufnahmestart beziehen. Für ein längeres Fenster ergeben 6 MHz bei 100 M Samples etwa 16,67 s.

**Bei Messung am Zwischenadapter** bleibt dieser in beiden Durchläufen eingesteckt. Er kann bereits den Kartenschalter betätigen. Im Protokoll daher zwischen leerem Slot und leerem Adapter unterscheiden.

## 5. Spuren auswerten

| Beobachtung | Aussage |
|---|---|
| Kein erkennbarer Takt | Masse, Kontakte, Eingangsschwellen, Kartenschalter und Zeitfenster prüfen. Ein Zugriff kann außerhalb des Messbereichs liegen. |
| CMD0, CMD8, CMD55 und ACMD41 | Der Host versucht, die Karte zu initialisieren. Passende Antworten bestätigen die Kommunikation. |
| Plausibles CMD17 oder CMD18 | Der Host fordert einen oder mehrere Blöcke an. Ob die Übertragung gelang und was geladen wurde, bleibt offen. |
| Dekodierung bricht nach der Initialisierung ab | Höherer Takt, ein Pegelwechsel oder ein Kontaktproblem kommen infrage. |

Bei **400 kHz** liefert die gewählte Abtastrate 30 Messwerte pro Takt. Bei späteren **25 oder 50 MHz** reicht selbst die maximale Abtastrate des Analyzers von 24 MSa/s nicht aus. Durch Unterabtastung können scheinbar langsame Signale entstehen. Details zu Befehlen und Betriebsarten stehen in der [SD-Spezifikation, Kapitel 4](https://www.sdcard.org/cms/wp-content/themes/sdcard-org/dl.php?f=Part1_Physical_Layer_Simplified_Specification_Ver6.00.pdf) und der [Übersicht der SD Association](https://www.sdcard.org/developers/sd-standard-overview/bus-speed-default-speed-high-speed-uhs-sd-express/).

Für einen [Nachweis des Kernelstarts von microSD](boot.md) muss sich der Zugriff dem Bootloader und anschließend dem tatsächlich gestarteten Kernel zuordnen lassen. Die Karte kann auch erst vom laufenden Linux angesprochen werden. Echte Mitschnitte unter `private/` belassen und nur geprüfte, anonymisierte Beobachtungen teilen.
