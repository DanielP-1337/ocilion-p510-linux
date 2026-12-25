# Messprotokoll für die P510

[Anleitung](../docs/uart.md) · [Rückseite](P510_UART_Rueckseite.pdf) · [Oberseite](P510_UART_Messblatt.pdf) · [Auswertung des Bootlogs](../docs/boot.md)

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

## Spannungsfreie Platine

Kabel abziehen und Spannungsfreiheit prüfen. D1 ist die oberste eckige Öffnung der schwarzen Buchse, wenn die Anschlussleiste oben liegt.

| Widerstand in Ω | D1 | D2 | D3 | D4 |
|---|---|---|---|---|
| Bestätigter DC-Minuspol | | | | |
| TP24 | | | | |
| TP23 | | | | |
| TP22 | | | | |

## Beim Einschalten

| Kontakt | Ruhepegel in V | Signal min/max in V | Kürzester Puls in µs | Zeit und Beobachtung |
|---|---|---|---|---|
| D1 | | | | |
| D2 | | | | |
| D3 | | | | |
| D4 | | | | |

## Auswertung

- Welche Verbindungen und welche Logikpegel sind durch Messungen belegt?
- Mit welchen Empfangsparametern ist Text wiederholt lesbar?
- Welche Meldungen erscheinen vor der ersten Kernelmeldung?
- Welche Beobachtung ordnet das Medium dem externen Slot zu?
- Woran lässt sich die Herkunft des laufenden Kernels erkennen?
- Welche Fragen bleiben offen?
