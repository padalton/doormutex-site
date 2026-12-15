---
title: Loslegen
slug: loslegen
description: Den DoorMutex-Hub betreiben, Google Kalender verbinden, den Linux-Companion, das KDE-Widget und das Stream-Deck-Plugin installieren und die Handys einrichten.
lead: Die Software läuft bereits; die erste Ampel ist gebaut, einen Bausatz oder ein Release der Hardware gibt es aber noch nicht. Das brauchst du.
menus:
  main:
    weight: 30
---

1. **Einen Hub.** Einen kleinen Docker-Container in deinem Heimnetz – Homelab, NAS oder Raspberry Pi. Das Image `ghcr.io/padalton/doormutex-hub` gibt es für amd64 und arm64. → [Hub](https://github.com/padalton/doormutex/blob/main/hub/README.md)
2. **Google Kalender** (optional). Du legst einen eigenen OAuth-Client in Google Cloud an und meldest dich in der Web-App des Hubs oder über den Desktop-Companion an – ohne Kopieren und Einfügen. → [Google Kalender](https://github.com/padalton/doormutex/blob/main/docs/google-calendar.md)
3. **Den Desktop-Companion** für Linux: Mikrofon, Kamera, Bildschirmsperre und Benachrichtigungen. Pakete für Debian/Ubuntu, Fedora/openSUSE und Arch oder ein einzelnes Programm. → [Companion](https://github.com/padalton/doormutex/blob/main/companion/README.md)
4. **Das KDE-Plasma-Widget.** In Plasma: *Miniprogramme hinzufügen → Neue Miniprogramme holen*, nach *doormutex* suchen – oder im [KDE Store](https://store.kde.org/p/2380911). Einrichtung: [Widget](https://github.com/padalton/doormutex/blob/main/plasmoid/README.md)
5. **Stream Deck** (optional). `doormutex-X.Y.Z.streamDeckPlugin` aus dem [neuesten Release](https://github.com/padalton/doormutex/releases/latest) installieren – in OpenDeck: *Plugins → Install from file*; in der Elgato-App: Doppelklick. → [Stream-Deck-Plugin](https://github.com/padalton/doormutex/blob/main/streamdeck/README.md)
6. **Handys.** In der Web-App ein Handy hinzufügen (*Einstellungen → Handy hinzufügen*) und den QR-Code scannen. → [iPhone und Apple-Kurzbefehle](https://github.com/padalton/doormutex/blob/main/docs/apple-shortcuts.md) · [Android](https://github.com/padalton/doormutex/blob/main/docs/android.md) · [Android-App mit Widgets](https://github.com/padalton/doormutex-android) (geschlossener Test)
7. **Eine Ampel.** Bis die DoorMutex-Ampel ihr Release hat, gibt es drei Wege: eine smarte Lampe in Home Assistant (der Hub meldet sich über MQTT-Discovery an), ein beliebiger ESP32 mit drei LEDs und dem [ESPHome-Beispiel](https://github.com/padalton/doormutex/blob/main/firmware/README.md#esphome-mains-power) oder der [Steckbrett-Prototyp](https://github.com/padalton/doormutex/blob/main/docs/breadboard.md) aus fertigen Modulen – seine Firmware wird [im Browser installiert]({{< relref "flash" >}}).

Die Anleitungen sind auf Englisch. Fragen, Ideen, Fehler: [GitHub Issues](https://github.com/padalton/doormutex/issues).
