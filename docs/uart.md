# Die mögliche serielle Schnittstelle

[Zur Übersicht](../README.md) · [Messblatt Rückseite](../measurements/P510_UART_Rueckseite.pdf) · [Messblatt Oberseite](../measurements/P510_UART_Messblatt.pdf) · [Protokollvorlage](../measurements/Protokoll.md)

## Warum zuerst die Buchse D?

Die [EKT-Anschlusszeichnung](https://developers.ekt-digital.com/assets/images/serial_cable.jpg) zeigt bei einer **DSD9615i** ein dreiadriges Kabel an einer vierpoligen Buchse auf der Unterseite. Die P510 hat eine ähnlich platzierte Buchse. Links daneben liegen drei gut zugängliche Testpunkte. Deshalb hat die Buchse Vorrang vor J15. Die Zeichnung gibt weder die Kontaktfolge noch die Logikspannung der P510 vor.

**Es liegt noch keine Messung vor.** Keiner der vier Kontakte ist bisher als Masse, TX, RX oder Versorgung identifiziert. Die Aufdrucke `CN1` und `CN12` neben dem Feld erlauben auf dem Foto keine sichere Zuordnung.

[![Rückseite mit TP24, TP23 und TP22 sowie den vier Kontakten der Buchse D](../images/uart-back.png)](../measurements/P510_UART_Rueckseite.pdf)

## Orientierung am Gerät

Die Anschlussleiste mit HDMI liegt auf beiden Fotos oben. Die Markierungen sind in den beiden ausfüllbaren PDFs dargestellt. Die Kürzel gelten nur innerhalb dieses Projekts.

| Kürzel | Ansicht und Lage | Nummerierung im Messblatt |
|---|---|---|
| D | Unterseite unten rechts, schwarze Buchse mit vier eckigen Öffnungen | D1 oben bis D4 unten. Die runde Bohrung oberhalb auslassen. |
| TP | Unterseite direkt links neben D, drei große goldene Flächen | Aufdruck von oben nach unten **TP24**, **TP23**, **TP22** |
| C | Vier offene Lötaugen ganz am Rand, rechts neben D. Von der Oberseite gesehen unten links. | C1 oben bis C4 unten. Die Reihen C und D sind gegeneinander versetzt. |
| A / J15 | Oberseite zwischen microSD-Slot und Kühlkörper | A1 unten am eckigen Pad bis A4 oben |
| B / CN2 | Oberseite über dem Kühlkörper | B1 links am eckigen Pad bis B6 rechts |

Die Nähe zweier Kontakte beweist keine elektrische Verbindung. Das [Messblatt zur Rückseite](../measurements/P510_UART_Rueckseite.pdf) zeigt den Ausschnitt mit den einzelnen Leitlinien zu D und TP.

[![Oberseite mit A an J15, B an CN2 und C am Platinenrand](../images/uart-front.png)](../measurements/P510_UART_Messblatt.pdf)

## Messfolge

1. **Spannungsfrei messen.** Alle Kabel einschließlich HDMI, USB, Ethernet und Netzteil abziehen. Spannungsfreiheit prüfen. Den Widerstand der zusammengehaltenen Messspitzen als Referenz notieren.
2. **Verbindungen prüfen.** Jeden Kontakt D1 bis D4 gegen den eindeutig identifizierten Minuspol der DC-Buchse sowie gegen TP24, TP23 und TP22 messen. Werte nahe dem Leitungswiderstand sprechen für eine direkte Verbindung. Der Durchgangsprüfer allein kann auch niederohmige Bauteile erfassen.
3. **Beim Kaltstart beobachten.** Eine Masseklemme nur mit bestätigter, zur Gerätemasse des Oszilloskops kompatibler Platinenmasse verbinden. Einen hochohmigen 10×-Tastkopf verwenden. Netzteil anschließen und Ruhepegel, Amplitude sowie Pulsdauer festhalten. Ein konstanter High-Pegel kann mehrere Ursachen haben. Wiederholte Datenblöcke sind ein besserer Hinweis auf TX.
4. **Passiv mitlesen.** Erst nach der Pegelmessung einen geeigneten Logik-UART-Empfänger wählen. Zum Verkabeln die Box ausschalten. Adapter-GND an bestätigte Masse und Adapter-RX an den vermuteten Board-TX anschließen. **Adapter-TX und VCC bleiben frei.** Keine Pins brücken. Weder 1,8 V noch 3,3 V sind für dieses Board bestätigt.
5. **Ausgabe prüfen.** Die [EKT-Anleitung](https://developers.ekt-digital.com/development/connection/) verwendet 115200 Baud, acht Datenbits, keine Parität, ein Stoppbit und keine Flusssteuerung. Das entspricht 8,68 µs pro Bit. Ein Puls kann mehrere Bits umfassen. Entscheidend sind wiederholt lesbare Startmeldungen. Ohne Daten bleibt die Funktion offen.

## Einordnung der Beobachtung

| Beobachtung | Belastbare Aussage |
|---|---|
| Nahezu gleicher Widerstand wie an kurzgeschlossenen Messspitzen | Mögliche gemeinsame Leiterbahn. Gegen eine zweite bekannte Referenz prüfen. |
| Impulse beim Einschalten | Der Kontakt ist aktiv. Die Art des Protokolls bleibt offen. |
| Lesbarer, wiederholbarer Bootlog | Eine serielle Ausgabe und ihre Empfangsparameter sind für diesen Hardwarestand belegt. |
| Kein lesbarer Text | Die Ursache bleibt offen. Mögliche Gründe sind eine andere Datenrate, ein anderes Protokoll oder ein inaktiver Anschluss. |

Die [Fluke-Anleitung zur Widerstandsmessung](https://assets.fluke.com/manuals/287_289_umeng0100.pdf#page=39), der [Tektronix-Leitfaden zum Oszilloskop](https://www.tek.com/en/documents/primer/setting-and-using-oscilloscope) und die [Saleae-Grundlagen zur seriellen Übertragung](https://www.saleae.com/support/protocol-analyzers/learn-digital-protocols/learn-asynchronous-serial) erläutern die Messverfahren. Die Ergebnisse lassen sich mit der [Protokollvorlage](../measurements/Protokoll.md) dokumentieren.
