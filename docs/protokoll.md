# Protokoll und Adressen

1200 Baud, 8N2, eine gemeinsame Datenleitung für beide Richtungen.

- **Anfrage:** 2 Byte, Bereich (`0x00` RAM, `0x20` EEPROM) und Adresse
- **Antwort:** 2 Byte, Prüfsumme und Wert. Prüfsumme = (Bereich + Adresse + Wert) modulo 256
- Der ESP32 empfängt zusätzlich sein eigenes Echo, insgesamt also 4 Byte.

## Adressen am P1

| Bereich | Adresse | Wert | Geprüft |
|---|---|---|---|
| RAM | 0x01 | Raumtemperatur in halben Grad | ja |
| RAM | 0x21 | Status, siehe unten | nur 0 = Aus |
| RAM | 0x5A | Rauchgastemperatur in °C | ja, bei kaltem Ofen |
| RAM | 0x34 | Leistungsstufe aktuell | noch nicht im Betrieb |
| RAM | 0x37 | Drehzahl Rauchgasgebläse, Wert × 10 + 250, 0 = aus | noch nicht im Betrieb |
| RAM | 0x42 | zweiter Kandidat für die Drehzahl | noch nicht im Betrieb |
| RAM | 0x65 bis 0x6A | Wochentag, Stunde, Minute, Tag, Monat, Jahr | passt zur Ofenuhr |
| RAM | 0x87 bis 0x96 | Displaytext, ASCII | ja, „OFF“ |
| EEPROM | 0x7D | Solltemperatur in °C | plausibel |
| EEPROM | 0x7F | Leistungsstufe eingestellt | ja |

## Zustände

0 Aus, 1 Start, 2 Pellets laden, 3 Zündung, 4 Betrieb, 5 Brennschale reinigen, 6 Endreinigung, 7 Standby, 8 Alarm keine Pellets, 9 Alarm keine Zündung, 10 Alarm. Die Liste stammt von anderen Micronova-Öfen.

## Baustein micronova von ESPHome

Der fertige Baustein lieferte am P1 Zeitüberschreitungen und falsche Prüfsummen. Vermutlich gibt er den Empfang nach dem Senden zu spät frei. Mit der eigenen Abfrage in `esphome/pelletofen.yaml` kamen alle Antworten an.

## Schreiben

Bisher wurde nichts geschrieben. Die Konfiguration enthält nur Leseanfragen.
