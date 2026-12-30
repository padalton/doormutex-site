---
title: DoorMutex
description: "DoorMutex ist eine Open-Source-Ampel fürs Homeoffice – ein Statuslicht (Busy Light), das an Mikrofon, Kamera, Kalender und Bildschirmsperre erkennt, ob du gestört werden darfst: rot, gelb oder grün."
seoTitle: "DoorMutex – die Open-Source-Ampel fürs Homeoffice"
headline: Eine Ampel fürs Homeoffice.
lead: "Schon vom Gang aus sieht die Familie, ob es sich lohnt, reinzukommen. DoorMutex erkennt das selbst – an Mikrofon, Kamera, Kalender und Bildschirmsperre – und du kannst jederzeit übersteuern."
actions:
  - label: So funktioniert's
    url: /funktionen/
    primary: true
  - label: Loslegen
    url: /loslegen/
  - label: Quellcode auf GitHub
    url: https://github.com/padalton/doormutex
signals:
  - light: red
    name: Rot – bitte nicht stören
    text: Ein Meeting oder ein Anruf. Bitte nicht reinkommen.
  - light: yellow
    name: Gelb – am Arbeiten
    text: Reinkommen, wenn es wichtig ist.
  - light: green
    name: Grün – herein!
    text: Nichts los. Komm rein!
  - light: off
    name: Aus – nicht da
    text: Der PC ist gesperrt oder aus. Niemand im Büro.
---

{{< gallery >}}
{{< screenshot src="images/light-stairwell.jpg" alt="Die erste DoorMutex-Ampel an einem weißen Stiegengeländer: eine schwarze Miniatur-Verkehrsampel, die grüne Lampe leuchtet, das E-Ink-Schild darunter zeigt Herein, bis Mittwoch 08:00, nichts geplant" caption="Die erste Ampel, seit Dezember 2026 am Stiegengeländer: Grün, und „Herein“ am Schild." >}}
{{< screenshot src="images/light-stairwell-side.jpg" alt="Dieselbe Ampel von der Seite: drei Lampen unter ihren Blenden, das Gehäuse hält mit einer Magnetplatte am Geländerpfosten" caption="Magnete halten sie am Stahlgeländer – keine Schrauben, kein Kabel." >}}
{{< /gallery >}}

## Wie die Ampel entscheidet

Jede Quelle meldet einen Anspruch, der stärkste gewinnt:

1. **Mikrofon oder Kamera in Verwendung → rot.** Das schlägt alles, sogar eine manuelle Einstellung: Ein spontaner Anruf schaltet die Ampel sofort auf Rot.
2. **PC gesperrt, heruntergefahren oder im Standby → aus.** Der Desktop-Companion meldet sich ab. Verstummt er ohne Abmeldung, zeigt die Ampel eine Störung.
3. **Von Hand gesetzt oder Pomodoro.** Über das KDE-Widget, ein Stream Deck, die Web-App, ein Handy oder Home Assistant. Eine manuelle Einstellung endet immer: nach einer Dauer, mit dem Termin, mit Arbeitsende, bei der nächsten automatischen Änderung – oder erst, wenn du ausdrücklich „unbegrenzt“ gewählt hast.
4. **Kalender → rot oder gelb.** Videocalls sind rot; Fokuszeit und andere Termine gelb, ebenso Einladungen, die du mit „vielleicht“ beantwortet hast.
5. **Arbeitszeit → gelb,** mit österreichischen Feiertagen und deinen eigenen freien Tagen.
6. **Sonst → grün.**

Die Position der Lampe verrät die Bedeutung, wie im Straßenverkehr: Rot oben, Gelb in der Mitte, Grün unten – lesbar auch für alle, die Farben schlecht unterscheiden.

## Warnphasen wie im Straßenverkehr

Die Phasen folgen der österreichischen Straßenverkehrsordnung (StVO § 38):

| Ampel | Phase | Wann |
|---|---|---|
| Grün blinkend | letzter Aufruf | gleich beginnt ein Meeting |
| Rot / Gelb abwechselnd | letzter Aufruf aus Gelb | gleich beginnt ein Meeting, und die Ampel ist gelb |
| Rot + Gelb | gleich vorbei | das Meeting endet, danach Gelb oder Grün |
| Gelb blinkend | Störung | Hub oder WLAN weg, oder der PC ist ohne Abmeldung verstummt |

Standardmäßig dauern die Phasen Sekunden, wie an der Kreuzung. Pro Phase lässt sich stattdessen eine echte Vorwarnung einstellen, zum Beispiel drei oder fünf Minuten.

## Das E-Ink-Schild

Ein kleines 1,54″-E-Ink-Display unter der Ampel liefert das Kleingedruckte: **Uhrzeiten statt Countdown** – „bis 15:00“ –, den Grund, etwa „Videocall“ oder „Kamera aktiv“, wann du wieder frei bist, eine kurze eigene Nachricht und den Akkustand. Weil sich der Inhalt nur mit dem Zustand ändert, braucht es im Ruhezustand keinen Strom. Termintitel werden nie angezeigt.

{{< gallery >}}
{{< screenshot src="images/eink-message-de.png" alt="E-Ink-Schild auf Deutsch mit einer Nachricht und dem Akkustand" caption="Mit Nachricht und Akkustand – das Schild spricht Deutsch oder Englisch." >}}
{{< screenshot src="images/eink-video-call-en.png" alt="E-Ink-Schild auf Englisch: Do not disturb, until 15:00, video call, free from 15:00" caption="Ein Videocall aus dem Kalender (englisches Schild)." >}}
{{< screenshot src="images/eink-fault-en.png" alt="E-Ink-Schild auf Englisch: Störung, der PC-Companion antwortet nicht" caption="Eine Störung: Der Desktop-Companion ist verstummt (englisches Schild)." >}}
{{< /gallery >}}

## Privat von Grund auf

- **Läuft bei dir zu Hause.** Ein kleiner Hub läuft in deinem eigenen Netzwerk. Es gibt keinen Cloud-Dienst und kein Konto bei uns.
- **Kalender nur lesend.** Die einzige Verbindung nach außen ist die Google-Calendar-API. Der Hub fragt nicht einmal die Termintitel ab.
- **Kein Ton, kein Bild.** Der Desktop-Companion meldet nur Ja/Nein-Signale wie „Mikrofon in Verwendung“, nie, was gesagt oder gezeigt wird.
- **Verschlüsselte Tokens.** Die Google-Anmeldetokens liegen verschlüsselt auf deinem Hub und verlassen ihn nie.

## Stand

*Stand: Dezember 2026.* Die Software läuft bereits, und es gibt Releases: der Hub mit seiner Web-App, der Linux-Desktop-Companion, das KDE-Widget und das Stream-Deck-Plugin. Eine Android-App mit Homescreen-Widgets ist im geschlossenen Test.

Die erste Ampel ist gebaut: Die Platine ist im Dezember 2026 gekommen, noch am selben Tag ins 3D-gedruckte Gehäuse gewandert und hängt jetzt am Stiegengeländer – siehe [Hardware]({{< relref "hardware" >}}). Eine zweite ist ebenfalls in Betrieb. Eine Akkuladung reicht geschätzt drei bis vier Wochen, und was der Zusammenbau gezeigt hat, fließt in den nächsten Druck ein. Wer noch keine Ampel hat, kann eine smarte Lampe in Home Assistant einspringen lassen.

[Verfolge das Projekt auf GitHub](https://github.com/padalton/doormutex) – alles ist [Open Source und Open Hardware]({{< relref "open-source" >}}).

{{< badge label="OpenSSF Best Practices" value="bestanden" href="https://www.bestpractices.dev/de/projects/18253" >}} {{< badge label="REUSE" value="konform" href="https://api.reuse.software/info/github.com/padalton/doormutex" >}} {{< badge label="OSHWA-zertifiziert" value="AT000010" href="https://certification.oshwa.org/at000010.html" >}}
