# Messung 01 · Durchgang und Gleichspannung an Buchse D

[Übersicht](../README.md) · [Kontaktplan](../docs/uart.md) · [Messblatt Rückseite](P510_UART_Rueckseite.pdf) · [PulseView](../docs/pulseview.md)

**M-net TVplus P510 UHD** · Platine `DIN4805vOCL` mit Aufdruck `20210709` · Dokumentiert am 25. Dezember 2026

An der vierpoligen Buchse D liegen die beiden äußeren Kontakte **D1 und D4 auf Masse**. An den beiden mittleren Kontakten **D2 und D3** zeigte das Multimeter jeweils konstant **3,29 V** gegen Masse an.

## Messpunkte auf der Unterseite

[![Unterseite der P510 mit den Testpunkten TP24, TP23 und TP22 links neben der schwarzen Buchse D und den Lötaugen C am rechten Rand](../images/uart-back.png)](../images/uart-back.png)

Die HDMI-Buchse liegt oben. Die vier eckigen Öffnungen der schwarzen Buchse von oben nach unten als D1 bis D4 zählen. Die vier Lötaugen am rechten Rand ebenfalls von oben nach unten als C1 bis C4 zählen. Die beiden Reihen sind gegeneinander versetzt.

## Ergebnisse mit dem Multimeter

Jede Zeile fasst die Punkte zusammen, zwischen denen Durchgang festgestellt wurde. Die letzte Spalte enthält die Beobachtung bei der Gleichspannungsmessung.

| Testpunkt | Buchse D | Lötaugen C | Gleichspannung gegen GND |
|---|---|---|---|
| **TP24** | D1 und D4 | C1 und C4 | Masse (GND), Bezugspunkt |
| **TP23** | D2 | C2 | konstant **3,29 V** |
| **TP22** | D3 | C3 | konstant **3,29 V** |

Für die Durchgangsprüfung liegen keine Widerstandswerte in Ω vor. Ein direkter Durchgang zwischen TP23 und TP22 ist durch die gleiche Spannungsanzeige weder belegt noch ausgeschlossen.

## Was bleibt offen?

„Konstant“ beschreibt die Anzeige des Multimeters. Kurze Impulse beim Einschalten können dabei unbemerkt bleiben. Für Start und späteren Betrieb liegen keine getrennten Messwerte vor. Ob TP23 oder TP22 Daten führen und ob es sich um UART handelt, ist offen. Eine Zuordnung zu TX, RX oder Versorgung steht noch aus.

Als Nächstes den Spannungsverlauf an TP23 und TP22 beim Kaltstart mit dem Oszilloskop prüfen. Minimum, Maximum, Ruhepegel und mögliche Impulse für beide Punkte getrennt im [Messprotokoll](Protokoll.md) erfassen. Vor dem Anschluss des Logic Analyzers die [Eingangsgrenzen und Schaltschwellen](../docs/pulseview.md) mit den gemessenen Pegeln vergleichen.
