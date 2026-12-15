---
title: Get started
description: Run the DoorMutex hub, connect Google Calendar, install the Linux companion, the KDE widget and the Stream Deck plugin, and set up the phones.
lead: The software runs today; the first light is built, but there is no kit and no release of the hardware yet. This is what you need.
menus:
  main:
    weight: 30
---

1. **A hub.** A small Docker container in your home network – a homelab, a NAS or a Raspberry Pi. The image `ghcr.io/padalton/doormutex-hub` is built for amd64 and arm64. → [Hub](https://github.com/padalton/doormutex/blob/main/hub/README.md)
2. **Google Calendar** (optional). You create your own OAuth client in Google Cloud and sign in from the hub's web app or through the desktop companion – nothing to copy and paste. → [Google Calendar](https://github.com/padalton/doormutex/blob/main/docs/google-calendar.md)
3. **The desktop companion** for Linux: microphone, camera, screen lock and notifications. Packages for Debian/Ubuntu, Fedora/openSUSE and Arch, or a single binary. → [Companion](https://github.com/padalton/doormutex/blob/main/companion/README.md)
4. **The KDE Plasma widget.** In Plasma: *Add Widgets → Get New Widgets*, search for *doormutex* – or on the [KDE Store](https://store.kde.org/p/2380911). Setup: [Widget](https://github.com/padalton/doormutex/blob/main/plasmoid/README.md)
5. **Stream Deck** (optional). Install `doormutex-X.Y.Z.streamDeckPlugin` from the [latest release](https://github.com/padalton/doormutex/releases/latest) – in OpenDeck: *Plugins → Install from file*; in the Elgato app: double-click. → [Stream Deck plugin](https://github.com/padalton/doormutex/blob/main/streamdeck/README.md)
6. **Phones.** Add a phone in the web app (*Settings → Add a phone*) and scan the QR code. → [iPhone and Apple Shortcuts](https://github.com/padalton/doormutex/blob/main/docs/apple-shortcuts.md) · [Android](https://github.com/padalton/doormutex/blob/main/docs/android.md) · [Android app with widgets](https://github.com/padalton/doormutex-android) (closed test)
7. **A light.** Until the DoorMutex light has its release, there are three ways: a smart lamp in Home Assistant (the hub announces itself via MQTT discovery), any ESP32 with three LEDs and the [ESPHome example](https://github.com/padalton/doormutex/blob/main/firmware/README.md#esphome-mains-power), or the [breadboard prototype](https://github.com/padalton/doormutex/blob/main/docs/breadboard.md) from ready-made modules – its firmware is [installed from the browser]({{< relref "flash" >}}).

Questions, ideas, bugs: [GitHub issues](https://github.com/padalton/doormutex/issues).
