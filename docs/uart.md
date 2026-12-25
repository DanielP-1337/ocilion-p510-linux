# Die mögliche serielle Schnittstelle

[Zur Übersicht](../README.md) · [Messblatt Rückseite](../measurements/P510_UART_Rueckseite.pdf) · [Messblatt Oberseite](../measurements/P510_UART_Messblatt.pdf) · [PulseView](pulseview.md) · [Protokollvorlage](../measurements/Protokoll.md)

## Warum zuerst die Buchse D?

Die [EKT-Anschlusszeichnung](https://developers.ekt-digital.com/assets/images/serial_cable.jpg) zeigt bei einer **DSD9615i** ein dreiadriges Kabel an einer vierpoligen Buchse auf der Unterseite. Die P510 hat eine ähnlich platzierte Buchse. Links daneben liegen drei gut zugängliche Testpunkte. Deshalb hat die Buchse Vorrang vor J15. Die Zeichnung gibt weder die Kontaktfolge noch die Logikspannung der P510 vor.

Bei der [ersten Multimetermessung](../measurements/01-multimeter.md) hatten D1 und D4 Durchgang zu Masse (TP24). An D2 (TP23) und D3 (TP22) zeigte das Multimeter jeweils konstant 3,29 V an. Ob die beiden mittleren Kontakte als TX, RX oder Versorgung dienen, ist offen. Die Aufdrucke `CN1` und `CN12` neben dem Feld erlauben auf dem Foto keine sichere Zuordnung.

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

## A · Masse suchen

1. Die Platine auf eine isolierende Unterlage legen. Netzteil, HDMI, USB, LAN und Messgeräte abziehen. Für den ersten Kaltstart den microSD-Slot leer lassen.
2. Am Multimeter Schwarz in `COM` und Rot in `V/Ω` stecken. Zuerst in `V⎓` auf Restspannung prüfen. Erst bei spannungsfreier Platine auf Widerstand umschalten. **Niemals unter Spannung Widerstand oder Durchgang messen.**
3. Messspitzen zusammenhalten. Leitungswiderstand notieren oder mit `REL` kompensieren. Den Minusanschluss der DC-Buchse anhand der bestätigten Netzteilpolarität und der Buchsenkontakte identifizieren. Die Lage eines Pads oder eine Metallabschirmung reicht als Nachweis nicht aus.
4. Schwarz an diesen Minusanschluss legen und Rot nacheinander an D1 bis D4. Jeden Widerstand in Ω notieren. Ein stabiler Wert nahe dem Leitungswiderstand spricht für Masse. Den Befund an einem zweiten bekannten Massepunkt gegenprüfen. Bei unklarer Zuordnung die Masseklemme des Analyzers noch nicht anschließen.

## B · Testpunkte zuordnen

Die Platine bleibt spannungsfrei. Jeden Kontakt D1 bis D4 gegen **alle drei** Testpunkte messen. Die folgende Matrix entspricht dem [Messblatt zur Rückseite](../measurements/P510_UART_Rueckseite.pdf). Für einen Messwert oberhalb des Bereichs `OL` eintragen.

| Widerstand in Ω | D1 | D2 | D3 | D4 |
|---|---|---|---|---|
| DC-Minus | | | | |
| TP24 | | | | |
| TP23 | | | | |
| TP22 | | | | |

Ein Durchgangsprüfer kann auch über einen Serienwiderstand piepen. Deshalb den Zahlenwert festhalten. Ein eindeutig zugeordneter Testpunkt kann später den Kontakt zur kleinen Buchse erleichtern. Die Zuordnung allein verrät noch keine Signalfunktion.

## C · Spannung gegen bestätigte Masse messen

1. Zurück auf **Gleichspannung** schalten, bei manueller Bereichswahl zunächst auf 20 V oder höher. Schwarz sicher an bestätigter Platinenmasse fixieren. Auf ausreichend Abstand zwischen den Prüfspitzen achten.
2. Nur das passende Netzteil anschließen. Rot mit einer isolierten Feinmessspitze jeweils an einen Kontakt führen. Die Anzeige beim Start und nach dem Hochfahren getrennt in der [Protokollvorlage](../measurements/Protokoll.md) erfassen. Vor dem Umstecken von Klemmen die Versorgung wieder trennen.

| Anzeige | Was sie bedeuten kann | Nächster Schritt |
|---|---|---|
| 0 V | Masse, inaktive Leitung oder Low-Pegel | Mit dem Widerstandsbefund aus A vergleichen. |
| Konstant etwa 1,8 V oder 3,3 V | Versorgung oder ruhende Signalleitung | Auf kurze Impulse prüfen. RX und VCC bleiben offen. |
| Beim Start wechselnder oder mittlerer Wert | Datenaktivität oder Spannungsänderung beim Hochlauf | Signalverlauf mit dem Oszilloskop prüfen. |
| Ab 5 V, negative oder ungeklärte Spannung | Eingangskompatibilität ungeklärt | Den Kontakt für diesen Versuch vom Analyzer getrennt lassen. |

## D · Signalpegel und Aktivität prüfen

Das [Multimeter kann kurze Spitzen übersehen](https://www.fluke.com/en/learn/blog/predictive-maintenance/troubleshooting-dc-power-supply-with-digital-multimeter). Bei unbekannten Leitungen den tatsächlichen Spannungsbereich mit einem hochohmigen 10×-Tastkopf beim Kaltstart prüfen. Die Masseklemme eines geerdeten Oszilloskops darf nur an einen bestätigten, mit Schutzleiterpotential verträglichen Massepunkt. Bei ungeklärtem Massebezug die Messung unterbrechen.

Minimum, Maximum, Ruhepegel und kürzeste wiederkehrende Pulsdauer notieren. **Erst wenn Masse, Eingangsspannungsbereich und Logikschwellen geklärt sind**, die [Aufnahme mit dem 8-Kanal-Analyzer](pulseview.md) vorbereiten. Für einen ersten Bootlog genügen Masse und die Sendeleitung der Box.

Falls später ein separater USB-UART-Adapter zum Einsatz kommt, bei ausgeschalteter Box Adapter-GND an bestätigte Masse und den pegelkompatiblen Adapter-RX an Board-TX legen. Adapter-TX und VCC bleiben frei. Für die PulseView-Aufnahme genügt der Logic Analyzer allein.

## Einordnung der Beobachtung

| Beobachtung | Belastbare Aussage |
|---|---|
| Nahezu gleicher Widerstand wie an kurzgeschlossenen Messspitzen | Mögliche gemeinsame Leiterbahn. Gegen eine zweite bekannte Referenz prüfen. |
| Impulse beim Einschalten | Der Kontakt ist aktiv. Die Art des Protokolls bleibt offen. |
| Lesbarer, wiederholbarer Bootlog | Eine serielle Ausgabe und ihre Empfangsparameter sind für diesen Hardwarestand belegt. |
| Kein lesbarer Text | Die Ursache bleibt offen. Mögliche Gründe sind eine andere Datenrate, ein anderes Protokoll oder ein inaktiver Anschluss. |

Die [Fluke-Anleitung zur Widerstandsmessung](https://assets.fluke.com/manuals/287_289_umeng0100.pdf#page=39), der [Tektronix-Leitfaden zum Oszilloskop](https://www.tek.com/en/documents/primer/setting-and-using-oscilloscope) und die [Saleae-Grundlagen zur seriellen Übertragung](https://www.saleae.com/support/protocol-analyzers/learn-digital-protocols/learn-asynchronous-serial) erläutern die Messverfahren. Die Ergebnisse lassen sich mit der [Protokollvorlage](../measurements/Protokoll.md) dokumentieren.
