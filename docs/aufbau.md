# Aufbau

## Teile

| Teil | Anzahl | Aufgabe |
|---|---|---|
| ESP32-Entwicklungsboard, 2 × 19 Pins | 1 | eigenes USB-Netzteil |
| Optokoppler LTV 817C (wie PC817) | 2 | B empfängt, C sendet |
| Widerstand 10 kΩ | 1 | GPIO25 nach 3,3 V |
| Widerstand 220 Ω | 1 | Sendediode |
| Widerstand 470 Ω | 1 | Empfangsdiode |
| Sub-D-Stecker 9-polig, Stifte | 1 | Anschluss am Ofen |
| Lochraster 2,54 mm, 15 × 19 Löcher | 1 | etwa 40 × 50 mm |

## Schaltung

LTV 817C: Pin 1 Anode, 2 Kathode, 3 Emitter, 4 Kollektor.

| Optokoppler | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|
| B, Empfangen | Ofen 5 V (Sub-D 5) | über 470 Ω an Daten (Sub-D 7) | ESP GND | GPIO25, dazu 10 kΩ nach 3,3 V |
| C, Senden | ESP 3,3 V | über 220 Ω an GPIO26 | Ofen Masse (Sub-D 8) | Daten (Sub-D 7) |

ESP-GND und Ofen-Masse werden nicht verbunden.

Vorbilder verwenden einen dritten Optokoppler, der den Empfang während des Sendens abschaltet. Er entfällt hier, weil die Abfrage das eigene Echo mitliest und prüft. Der Betrieb ohne ihn ist auf dem Breadboard getestet.

## Breadboard

![Steckplan](bilder/steckplan-breadboard.png)

## Lochrasterplatine

![Lochrasterplan](bilder/lochrasterplan.png)

Die Lötseite oben gilt, wenn die Platine seitlich gewendet wird (Antenne bleibt oben, ESP32 dann links). Wer sie über die Oberkante wendet (Antenne unten, ESP32 rechts), nimmt diese Ansicht. Die Verdrahtung ist dieselbe:

![Lochrasterplan, über die Oberkante gewendet](bilder/lochrasterplan-ueber-oberkante.png)

- Optokoppler C sitzt um 180° gedreht, damit alle Ofenanschlüsse in Spalte A liegen.
- Die Spalten B und C bleiben lötfrei, sie trennen Ofen- und ESP-Seite.
- Die Pinreihenfolge mit dem Aufdruck des eigenen Boards vergleichen.
- Vor dem Anstecken prüfen, dass zwischen A12 (Ofen-Masse) und F14 (ESP-GND) kein Durchgang ist.
