# Aduro P1 lokal in Home Assistant

Pelletofen Aduro P1 (Steuerung Micronova N100) über einen ESP32 mit ESPHome auslesen, ohne Cloud und ohne App. Angeschlossen wird außen an der 9-poligen Sub-D-Buchse. Optokoppler trennen ESP32 und Ofen elektrisch.

![Lochrasterplan](docs/bilder/lochrasterplan.png)

## Stand (29.12.2026)

| Punkt | Stand |
|---|---|
| Verbindung zum Ofen | läuft auf dem Breadboard, in den geprüften Runden waren alle 24 von 24 Antworten gültig |
| Status „Aus“, Raumtemperatur, eingestellte Leistungsstufe, Rauchgastemperatur, Displaytext | mit dem Display verglichen, stimmt |
| Solltemperatur | plausibel, nicht direkt am Display verglichen |
| Drehzahl, aktuelle Leistungsstufe, alle Zustände außer „Aus“ | noch nicht im Betrieb geprüft |
| Lochrasterplatine | gezeichnet, Verbindungen rechnerisch geprüft, noch nicht gelötet |
| Steuern | nicht enthalten, die Konfiguration liest nur |

## Entitäten

Status, Displaymeldung, Raumtemperatur, Rauchgastemperatur, Solltemperatur, Leistungsstufe eingestellt, Leistungsstufe aktuell, Drehzahl Rauchgasgebläse. Dazu ein Diagnosewert „Drehzahl Kandidat 42“, der nach dem Vergleich im Betrieb entfällt. Neue Werte kommen alle 20 Sekunden.

## Loslegen

1. Schaltung nach [docs/aufbau.md](docs/aufbau.md) aufbauen.
2. `esphome/secrets.yaml.example` nach `esphome/secrets.yaml` kopieren und eigene Werte eintragen.
3. ESP32 per USB bespielen: `esphome run esphome/pelletofen.yaml`
4. Ofen ausschalten, WLAN-Modul im Ofen abziehen und Sub-D anstecken, siehe [docs/anschluss.md](docs/anschluss.md).
5. Im Protokoll muss `Runde: 24 von 24 Antworten gueltig` stehen. Danach das Gerät in Home Assistant hinzufügen.

## Dokumentation

- [Anschluss am Ofen](docs/anschluss.md): Belegung der Sub-D-Buchse, Messwerte
- [Aufbau](docs/aufbau.md): Teile, Schaltung, Breadboard, Lochrasterplatine
- [Protokoll](docs/protokoll.md): Speicheradressen und Zustände
- `werkzeuge/`: Skripte, die die beiden Pläne zeichnen

## Gut zu wissen

- Bei diesem Ofen hat die Sub-D-Buchse erst Spannung geführt, nachdem das interne WLAN-Modul abgezogen und das Flachbandkabel der Buchse angesteckt war. Die Aduro-App geht dann nicht mehr.
- Das WLAN-Modul aufheben: Laut Handbuch muss der Ofen für Reklamationen zu Verbrennung oder Funktion online sein.
- Die Buchse führt kein RS232, sondern 5-V-Pegel. Keinen PC und keinen RS232-Adapter anstecken.
- Nachbau auf eigene Verantwortung. Das Projekt steht in keiner Verbindung zu Aduro oder Micronova.

## Nächste Schritte

1. Werte beim Anheizen mit dem Display vergleichen
2. Platine löten, Gehäuse für den 3D-Druck
3. Steuern in Stufen: Solltemperatur, Leistungsstufe, zuletzt Ein und Aus

## Quellen

- [fabrizioromanelli/Pellet-Stove-Control](https://github.com/fabrizioromanelli/Pellet-Stove-Control): N100-Anschluss und Speicheradressen
- [eni23/micronova-controller](https://github.com/eni23/micronova-controller) und [r-hmn/micronova_stove_esphome](https://github.com/r-hmn/micronova_stove_esphome): Vorbilder für die Schaltung
- [Handbuch der Aduro-P1-Serie](https://cdn.shopify.com/s/files/1/0951/9936/3397/files/Manual_Aduro_P1_series_DK-DE-UK-ES-IT.pdf?v=1770885945)
