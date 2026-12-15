---
title: Firmware installieren
description: Die Firmware der DoorMutex-Ampel per USB aus dem Browser aufspielen und ihr das WLAN geben – ohne Entwicklungsumgebung.
lead: Für die erste Installation und für eine Ampel, die nicht mehr startet. Eine laufende Ampel aktualisiert sich über das WLAN.
layout: flash
---

Diese Seite schreibt die Firmware **{{< firmware-version >}}** per USB auf eine Ampel und übergibt ihr dein WLAN. Die Dateien sind die aus dem [Release](https://github.com/padalton/doormutex/releases/tag/v{{< firmware-version >}}); diese Website lässt sich nicht bauen, wenn eine davon von der für sie notierten Prüfsumme abweicht.

## Du brauchst

- eine Ampel mit **PCB v1** oder den **Steckbrett-Aufbau** mit einem ESP32-C6-DevKitC-1 (dessen Buchse *USB*, nicht *UART*),
- ein USB-C-Kabel, das Daten überträgt,
- **Chrome oder Edge auf einem Computer**. Firefox und Safari haben kein Web Serial.

## Installieren

{{< flash board="pcb-v1" >}}Auf eine Ampel mit PCB v1 installieren{{< /flash >}}

{{< flash board="devkit" >}}Auf den Steckbrett-Aufbau installieren{{< /flash >}}

1. Klick auf den Knopf für deine Platine und wähle den Anschluss **USB JTAG/serial debug unit**.
2. **Löschen oder behalten.** Bei einer neuen Platine: löschen. Bei einer eingerichteten Ampel: Daten behalten, dann bleiben Einstellungen und WLAN erhalten.
3. **WLAN.** Nach der Installation fragt der Dialog nach deinem Netz (2,4 GHz) und dem Passwort.
4. **MQTT.** Öffne im Dialog *Logs & Console* und sag der Ampel, wo dein Broker ist und welches Profil des Hubs sie zeigt:

   ```
   set mqtt_url mqtt://192.168.1.10:1883
   set mqtt_user doormutex-light
   set mqtt_pass ••••••••
   set profile office
   restart
   ```

   `show` zeigt die Einstellungen und was die Ampel sieht, `help` alle Befehle. Die Ampel erscheint danach von selbst in Home Assistant.

**Eine Platine, die noch nie beschrieben wurde,** startet alle paar Sekunden neu, und ihr Anschluss kommt und geht dabei. Bring sie zuerst in den Download-Modus: **BOOT** halten, **RESET** kurz drücken, BOOT loslassen. Nach der Installation einmal RESET drücken.

## Spätere Updates

Eine eingerichtete Ampel holt sich neue Firmware über das WLAN: auf der Geräteseite der Ampel in Home Assistant *Update firmware* drücken oder ihr `ota` schicken. Mehr dazu in der [Firmware-Anleitung](https://github.com/padalton/doormutex/blob/main/firmware/README.md#updates-over-the-air) (englisch).

## Was mit deinen Daten passiert

Alles läuft in deinem Browser. Die Seite lädt die Firmware von doormutex.org und schreibt sie über das Kabel; dein WLAN-Passwort geht über dasselbe Kabel an die Ampel und sonst nirgendwohin. An diese Website oder an sonst jemanden wird nichts geschickt.

Das Installationsprogramm ist [ESP Web Tools](https://github.com/esphome/esp-web-tools) {{< ewt-version >}} ([seine Lizenzen](/vendor/esp-web-tools/{{< ewt-version >}}/LICENSES.txt)), ausgeliefert von dieser Website wie alles andere hier. Diese Seite und ihr englisches Gegenstück sind die einzigen auf doormutex.org, die JavaScript ausführen, abgesehen von der [Weiterleitung für die Google-Anmeldung](https://github.com/padalton/doormutex-site#google-sign-in-relay).
