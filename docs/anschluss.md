# Anschluss am Ofen

Gemessen an der Sub-D-Buchse hinten am Ofen, gegen Pin 7, WLAN-Modul abgezogen und Flachbandkabel der Buchse angesteckt. Pinnummern nach Norm, wie sie auf dem Stecker stehen.

| Pin | Leerlauf | Mit 1 kΩ gegen Pin 7 | Belegung |
|---|---|---|---|
| 7 | Bezug | | Masse |
| 8 | 5 V | 0,3 V | Daten (durch Antworten bestätigt) |
| 1 | 5 V | nicht gemessen | 5 V, versorgt die Empfangsseite der Schaltung |
| 3 | 20 V | nicht gemessen | Versorgung, bleibt frei |
| 5 | 5 V | 0,3 V | Signal, Funktion unbekannt, bleibt frei |
| 6 | 0 V | | vermutlich Masse, bleibt frei |
| 2, 4, 9 | 5 V | nicht gemessen | unbekannt, bleiben frei |

Pin 5 und 8 haben rund 16 kΩ Innenwiderstand und taugen nicht als Versorgung.

Bis zum 30.12.2026 standen hier spiegelverkehrte Nummern, weil die Buchse von vorn in der falschen Richtung gezählt war. Von vorn auf die Buchse gesehen, breite Reihe oben, sitzt Pin 1 **rechts**. Vor dem Einstecken messen: Pin 1 und Pin 8 müssen je plus 5 V gegen Pin 7 führen.

## Anschluss SERIAL auf der Steuerplatine

Der 4-polige Anschluss SERIAL im Ofen (Raster 2,54 mm) wird nicht benutzt. Ab dem Massestift gemessen: Masse, 5 V, 20 V, 5 V. Laut dem N100-Projekt in den Quellen ist der zweite Stift die Datenleitung; am P1 ist das nicht geprüft.

## Kabel

Rund 30 cm Telefon- oder Netzwerkkabel. Daten und Masse in ein Adernpaar, 5 V und Masse in das zweite. Das Buchsengehäuse nicht mit ESP-GND verbinden und nur bei ausgeschaltetem Ofen stecken.

Ein altes USB-Kabel mit Datenadern reicht ebenfalls: Rot an Pin 1 (Platine A3), Schwarz und Weiß an Pin 7 (A11 und A12), Grün an Pin 8 (A15). Aderfarben vorher durchmessen, Schirm beidseitig isolieren.

![Belegung des Sub-D-Steckers](bilder/sub-d-stecker.png)
