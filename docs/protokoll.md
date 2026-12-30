# Protokoll und Adressen

1200 Baud, 8N2, eine gemeinsame Datenleitung für beide Richtungen.

- **Anfrage:** 2 Byte, Bereich (`0x00` RAM, `0x20` EEPROM) und Adresse
- **Antwort:** 2 Byte, Prüfsumme und Wert. Prüfsumme = (Bereich + Adresse + Wert) modulo 256
- Der ESP32 empfängt zusätzlich sein eigenes Echo, insgesamt also 4 Byte.

## Adressen am P1

| Bereich | Adresse | Wert | Geprüft |
|---|---|---|---|
| RAM | 0x01 | Raumtemperatur in halben Grad | ja |
| RAM | 0x21 | Status, siehe unten | 0 bis 4 |
| RAM | 0x5A | Rauchgastemperatur in °C | ja, 22 bis 94 °C |
| RAM | 0x34 | Leistungsstufe aktuell | plausibel |
| RAM | 0x37 | Drehzahl Rauchgasgebläse, Wert × 10 + 250, 0 = aus | ja, 1570 bis 1660 U/min |
| RAM | 0x42 | vermutlich Vorgabe für die Drehzahl, wird nicht abgefragt | nein |
| RAM | 0x65 bis 0x6A | Wochentag, Stunde, Minute, Tag, Monat, Jahr | passt zur Ofenuhr |
| RAM | 0x87 bis 0x96 | Displaytext, ASCII | ja |
| EEPROM | 0x7D | Solltemperatur in °C | plausibel |
| EEPROM | 0x7F | Leistungsstufe eingestellt | ja |

## Zustände

| Wert | Name | Displaytext am P1 |
|---|---|---|
| 0 | Aus | OFF |
| 1 | Start | START |
| 2 | Zündung | PREHEATI(NG) WAIT, PELLET LOAD, FLAME WAIT |
| 3 | Flamme erkannt | FIRE PRESENT |
| 4 | Betrieb | WORK |
| 5 | Brennschale reinigen | BURN POT CLEANING |
| 6 | Endreinigung | FINAL CLEANING |
| 7 | Standby | noch nicht beobachtet |
| 8 bis 10 | Alarme | noch nicht beobachtet |

Im Betrieb reinigt der Ofen alle 30 Minuten die Brennschale, Status 5 stand dabei jeweils höchstens 40 Sekunden an.

Die Werte 7 bis 10 stammen von anderen Micronova-Öfen.

Beim Ausschalten am 29.12.2026 folgte auf „Betrieb“ direkt die Endreinigung. Sie dauerte knapp 28 Minuten (am 30.12.2026 über den ESP32 ausgelöst gut 30 Minuten), das Gebläse lief dabei mit rund 2500 U/min. Danach stand der Ofen auf „Aus“. Die aktuelle Leistungsstufe blieb auch nach dem Ausschalten auf 2, sie sagt also nur im Betrieb etwas aus.

## Displaytext

Beim Zünden wechselt der Ofen etwa alle 1,5 Sekunden zwischen „PELLET LOAD“ und „FLAME WAIT“. Weil der Text Zeichen für Zeichen gelesen wird, vermischen sich dabei leicht beide. Die Abfrage liest ihn deshalb doppelt, wartet bei Unterschieden auf den Wechsel und meldet dann beide Texte zusammen.

## Baustein micronova von ESPHome

Der fertige Baustein lieferte am P1 Zeitüberschreitungen und falsche Prüfsummen. Vermutlich gibt er den Empfang nach dem Senden zu spät frei. Mit der eigenen Abfrage in `esphome/pelletofen.yaml` kamen alle Antworten an.

## Schreiben

Ein Schreibbefehl besteht aus vier Byte: Speicherbereich plus 0x80, Adresse, Wert, Prüfsumme (Summe der ersten drei Byte). Für die Solltemperatur 22 °C also `A0 7D 16 33`. Das Format stammt aus dem [Micronova-Baustein von ESPHome](https://github.com/esphome/esphome/tree/dev/esphome/components/micronova).

Der P1 hat das Schreiben von Solltemperatur und Leistungsstufe am 29.12.2026 angenommen, zurückgelesener Wert und Display stimmten überein. Am 30.12.2026 klappte beides auch im Betrieb. Der Ofen übernahm Stufe 3 nach etwa einer Minute, dabei stieg die Drehzahl des Rauchgasgebläses von rund 1580 auf 1680 U/min.

In Home Assistant gibt es dafür die Aktionen `esphome.pelletofen_solltemperatur_schreiben` (15 bis 25 °C) und `esphome.pelletofen_leistungsstufe_schreiben` (Stufe 1 bis 3). Beide schreiben nur bei Status „Aus“ oder „Betrieb“, nur bei geändertem Wert und ohne Wiederholung. Danach liest der ESP32 sofort zurück.

### Ein- und Ausschalten

Beides wurde am 30.12.2026 am Ofen geprüft.

Geschaltet wird über RAM 0x21, wie im ESPHome-Baustein und bei [eni23](https://github.com/eni23/micronova-controller):

| Wert | Wirkung | Bedingung in der Konfiguration |
|---|---|---|
| 0x01 | Start | nur bei Status „Aus“ |
| 0x06 | Endreinigung, danach Aus | nur bei Status 1 bis 5 oder 7 |

0x00 („force off“ bei eni23) sendet die Konfiguration nie, weil der Ofen dabei vermutlich ohne Nachlauf abschaltet. Die Aktionen heißen `esphome.pelletofen_ofen_einschalten` und `esphome.pelletofen_ofen_ausschalten`.

### Uhr stellen

Lesen: RAM 0x65 bis 0x6A enthalten Wochentag (1 = Montag), Stunde, Minute, Tag, Monat und Jahr als normale Zahlen.

Schreiben: EEPROM, BCD-codiert (11 Uhr = 0x11), Adressen nach [eni23](https://github.com/eni23/micronova-controller):

| Adresse | Inhalt |
|---|---|
| 0xF8 | Wochentag |
| 0xF9 | Stunde |
| 0xFA | Minute |
| 0xFB | Tag |
| 0xFC | Monat |
| 0xFD | Jahr |

Am P1 am 30.12.2026 geprüft. Der Ofen übernahm die neue Zeit erst nach rund einer Minute ins RAM. Auf einen Schreibbefehl antwortet er mit Prüfsumme und Wert, bei `A0 FD 26 C3` also mit `C3 26`.
