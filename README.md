# Aduro P1 lokal in Home Assistant

Pelletofen Aduro P1 (Steuerung Micronova N100) über einen ESP32 mit ESPHome auslesen, ohne Cloud und ohne App. Angeschlossen wird außen an der 9-poligen Sub-D-Buchse. Optokoppler trennen ESP32 und Ofen elektrisch.

![Lochrasterplan](docs/bilder/lochrasterplan.png)

## Stand (30.12.2026)

| Punkt | Stand |
|---|---|
| Verbindung zum Ofen | läuft mit der gelöteten Lochrasterplatine, 29 von 29 Antworten gültig |
| Raumtemperatur, eingestellte Leistungsstufe, Rauchgastemperatur, Drehzahl, Displaytext | bei kaltem Ofen, beim Zünden und im Betrieb mit dem Display verglichen, stimmt |
| Solltemperatur | plausibel, nicht direkt am Display verglichen |
| Zustände Aus, Start, Zündung, Flamme erkannt, Betrieb, Brennschale reinigen, Endreinigung | beim Heizen und Ausschalten beobachtet, passen zum Displaytext |
| Aktuelle Leistungsstufe | plausibel: 1 beim Zünden, 2 im Betrieb bei eingestellter Stufe 2 |
| Uhr stellen | am 30.12.2026 geprüft, Abweichung danach 0 Minuten |
| Standby, Alarme | noch nicht beobachtet |
| Statusmeldung an ein anderes Gerät (HTTP) | läuft im Betrieb, die Sperre der Dunstabzugshaube gab die Haube nach dem Ausschalten des Ofens frei |
| Lochrasterplatine | am 30.12.2026 gelötet und am Ofen geprüft (Lesen) |
| Gehäuse | gedruckt, passt, Dateien in [gehaeuse/](gehaeuse/) |
| Solltemperatur schreiben | am 29.12.2026 bei „Aus“ (Display stimmt) und am 30.12.2026 im Betrieb geprüft |
| Leistungsstufe schreiben | am 29.12.2026 bei „Aus“ (Display stimmt) und am 30.12.2026 im Betrieb geprüft, der Ofen folgte von 2 auf 3 nach etwa einer Minute |
| Einschalten | am 30.12.2026 geprüft, vom Startbefehl bis „Betrieb“ 12 Minuten |
| Ausschalten | am 30.12.2026 geprüft, der Ofen startet die Endreinigung |

## Entitäten

Status, Displaymeldung, Raumtemperatur, Rauchgastemperatur, Solltemperatur, Leistungsstufe eingestellt, Leistungsstufe aktuell, Drehzahl Rauchgasgebläse. Dazu zwei Regler: „Solltemperatur einstellen“ (15 bis 25 °C) und „Leistungsstufe einstellen“ (1 bis 3). Sie wirken nur bei Status „Aus“ oder „Betrieb“ und zeigen immer den aus dem Ofen gelesenen Wert. Der Knopf „Uhrzeit synchronisieren“ stellt die Ofenuhr nach Home Assistant, „Abweichung Ofenuhr“ zeigt den Unterschied in Minuten (Sprünge um 1 Minute werden nicht gemeldet). Der Schalter „Ein/Aus“ startet den Ofen (nur bei „Aus“) oder löst die Endreinigung aus. Home Assistant gibt neue Schalter je nach Einstellung automatisch für Sprachassistenten frei, das sollte man hier abschalten. Neue Werte kommen alle 20 Sekunden.

## Loslegen

1. Schaltung nach [docs/aufbau.md](docs/aufbau.md) aufbauen.
2. `esphome/secrets.yaml.example` nach `esphome/secrets.yaml` kopieren und eigene Werte eintragen.
   Die Statusmeldung an eine Dunstabzugshaube ist optional: `haube_url` anpassen oder die im Kommentar genannten Blöcke entfernen.
3. ESP32 per USB bespielen: `esphome run esphome/pelletofen.yaml`
4. Ofen ausschalten, WLAN-Modul im Ofen abziehen und Sub-D anstecken, siehe [docs/anschluss.md](docs/anschluss.md).
5. Im Protokoll muss `Runde: 29 von 29 Antworten gueltig` stehen. Danach das Gerät in Home Assistant hinzufügen.

## Dokumentation

- [Anschluss am Ofen](docs/anschluss.md): Belegung der Sub-D-Buchse, Messwerte
- [Aufbau](docs/aufbau.md): Teile, Schaltung, Breadboard, Lochrasterplatine
- [Protokoll](docs/protokoll.md): Speicheradressen und Zustände
- `werkzeuge/`: Skripte, die die Pläne zeichnen

## Gut zu wissen

- Bei diesem Ofen hat die Sub-D-Buchse erst Spannung geführt, nachdem das interne WLAN-Modul abgezogen und das Flachbandkabel der Buchse angesteckt war. Die Aduro-App geht dann nicht mehr.
- Das WLAN-Modul aufheben: Laut Handbuch muss der Ofen für Reklamationen zu Verbrennung oder Funktion online sein.
- Die Buchse führt kein RS232, sondern 5-V-Pegel. Keinen PC und keinen RS232-Adapter anstecken.
- Nachbau auf eigene Verantwortung. Das Projekt steht in keiner Verbindung zu Aduro oder Micronova.

## Nächste Schritte

- Schalter „Ein/Aus“ in Home Assistant beim nächsten Heizen ausprobieren

## Quellen

- [fabrizioromanelli/Pellet-Stove-Control](https://github.com/fabrizioromanelli/Pellet-Stove-Control): N100-Anschluss und Speicheradressen
- [eni23/micronova-controller](https://github.com/eni23/micronova-controller) und [r-hmn/micronova_stove_esphome](https://github.com/r-hmn/micronova_stove_esphome): Vorbilder für die Schaltung
- [Handbuch der Aduro-P1-Serie](https://cdn.shopify.com/s/files/1/0951/9936/3397/files/Manual_Aduro_P1_series_DK-DE-UK-ES-IT.pdf?v=1770885945)

## Lizenz

Copyright (C) 2026 maddinthe

Code, Pläne, Anleitung und Gehäusedateien stehen unter der [GNU General Public License, Version 3](LICENSE) (GPL-3.0-only), ohne jede Gewährleistung.
