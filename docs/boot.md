# Woran erkennen wir einen Linux-Start von microSD?

[Zur Übersicht](../README.md) · [Quellenanalyse](Ocilion_P510_Quellenanalyse.md) · [microSD messen](microsd.md) · [UART-Messplan](uart.md)

## Stand der Recherche

Für die M-net P510 mit dem Platinenaufdruck `DIN4805vOCL` konnte bis zum 25. Dezember 2026 kein öffentlicher Bericht mit reproduzierbarem Start eines eigenen Linux-Kernels von microSD verifiziert werden. Ein undokumentierter Weg bleibt möglich.

Die Suche umfasste `Ocilion P510`, `M-net TVplus P510`, `STB-P510/220`, `EKT DIN4805v`, `DIN4805vOCL`, `4805vOCL` und Kombinationen mit `MT5251`, `MT5251A`, `microSD`, `Linux`, `U-Boot` und `Armbian`. Die veröffentlichte [Quellenanalyse](Ocilion_P510_Quellenanalyse.md) untersucht die beiden Archive aus der gemeinsamen Linux-Liste von Ocilion. Weitere Firmwarevarianten können sich unterscheiden.

[M-net, Seite 6](https://www.m-net.de/fileadmin/Service/Downloads/Konfigurationsanleitungen___Handbuecher/Handbuch_M-net_TVplus-Box_Modell_P510.pdf#page=6) ordnet den microSD-Slot dem Service bzw. der Verwendung auf Anweisung des Netzbetreibers zu und weist auf mögliche Auswirkungen angeschlossener Medien hin. Der genaue Zweck des Slots im frühen Startablauf bleibt offen.

## Was belegen Messung und Bootlog?

| Beobachtung | Aussage | Was noch zu prüfen ist |
|---|---|---|
| [Mitschnitt am externen Slot](microsd.md) zeigt CMD17 oder CMD18 | Der Host fordert einen oder mehrere Blöcke von der Karte an. | Wer fordert sie an, gelingt die Übertragung und was enthalten die Blöcke? |
| Linux meldet einen SD-Controller oder ein `mmcblk`-Gerät | Der Kernel kennt ein Speichergerät. | Welcher Controller gehört zur externen Karte? |
| Das Root-Dateisystem liegt auf der Karte | Linux nutzt die Karte für sein Dateisystem. | Der Kernel könnte vom internen Speicher stammen. |
| Eine frühe Meldung erwähnt MMC, SD oder Update-Dateien | Die Firmware prüft ein Medium oder eine Datei. | MMC kann auch internen eMMC-Speicher bezeichnen. Eine Dateisuche ist noch kein Start. |
| Der Bootloader lädt einen Kernel vom identifizierten externen Slot | Die Herkunft des geladenen Images ist dokumentiert. | Läuft genau dieser Kernel anschließend und ist es der eigene Build? |
| Ein eindeutig markierter eigener Kernel läuft nachweislich von dieser Karte | Das Projektziel auf diesem Board und Firmwarestand ist erreicht. | Getrennt festhalten, woher der erste Bootloader stammt und ob interne Änderungen nötig waren. |

Ein Bootloader im internen Speicher könnte einen externen Kernel laden. Die Frage, ob schon das Boot-ROM direkt von microSD startet, ist davon unabhängig. Die [U-Boot-Dokumentation zu MMC](https://docs.u-boot.org/en/stable/usage/cmd/mmc.html) erklärt den gemeinsamen Begriff für SD und eMMC. Welcher Bootloader auf diesem Gerät läuft, ist noch unbekannt.

## Erster Nachweis am Gerät

Zuerst einen unveränderten Kaltstart ohne Karte rein passiv erfassen. Platinenkennung, Gerätemodell, Firmwarestand, Zeitfolge, erkannte Speichermedien und den Übergang zum Kernel notieren. Falls es ein dokumentiertes Verfahren für die externe Karte gibt, zwei kontrollierte Startprotokolle vergleichen. Das interne Speichermedium soll unverändert bleiben.

Die Nummerierung von MMC-Geräten kann zwischen Bootloader und Kernel abweichen. Eine Zuordnung sollte sich auf Kartentyp, Kapazität, Controllerbezeichnung oder einen eindeutig dokumentierten Vergleich stützen.

## Perspektive für Home Assistant

Als erste Anwendung wäre ein lokales Dashboard am HDMI-Ausgang interessant. Dafür müssten neben dem Systemstart auch Grafikausgabe, Netzwerkanbindung und ein dauerhafter Browserbetrieb funktionieren. Ein reproduzierbarer Linux-Start wäre der erste Meilenstein. Für Home Assistant OS oder einen produktiven Serverbetrieb gibt es hier noch keinen Funktionstest.
