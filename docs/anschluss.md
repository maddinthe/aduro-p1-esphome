# Anschluss am Ofen

Gemessen an der Sub-D-Buchse hinten am Ofen, gegen Pin 8, WLAN-Modul abgezogen und Flachbandkabel der Buchse angesteckt.

| Pin | Leerlauf | Mit 1 kΩ gegen Pin 8 | Belegung |
|---|---|---|---|
| 8 | Bezug | | Masse |
| 7 | 5 V | 0,3 V | Daten (durch Antworten bestätigt) |
| 5 | 5 V | nicht gemessen | 5 V, versorgt die Empfangsseite der Schaltung |
| 3 | 20 V | nicht gemessen | Versorgung, bleibt frei |
| 1 | 5 V | 0,3 V | Signal, Funktion unbekannt, bleibt frei |
| 9 | 0 V | | vermutlich Masse, bleibt frei |
| 2, 4, 6 | 5 V | nicht gemessen | unbekannt, bleiben frei |

Pin 1 und 7 haben rund 16 kΩ Innenwiderstand und taugen nicht als Versorgung.

## Anschluss SERIAL auf der Steuerplatine

Der 4-polige Anschluss SERIAL im Ofen (Raster 2,54 mm) wird nicht benutzt. Ab dem Massestift gemessen: Masse, 5 V, 20 V, 5 V. Laut dem N100-Projekt in den Quellen ist der zweite Stift die Datenleitung; am P1 ist das nicht geprüft.

## Kabel

Rund 30 cm Telefon- oder Netzwerkkabel. Daten und Masse in ein Adernpaar, 5 V und Masse in das zweite. Das Buchsengehäuse nicht mit ESP-GND verbinden und nur bei ausgeschaltetem Ofen stecken.

Ein altes USB-Kabel mit Datenadern reicht ebenfalls: Rot an Pin 5 (Platine A3), Schwarz und Weiß an Pin 8 (A11 und A12), Grün an Pin 7 (A15). Aderfarben vorher durchmessen, Schirm beidseitig isolieren.

![Belegung des Sub-D-Steckers](bilder/sub-d-stecker.png)
