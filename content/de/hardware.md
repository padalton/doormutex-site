---
title: Hardware
description: Die DoorMutex-Ampel – ESP32-C6, drei Kammern, ein 1,54″-E-Ink-Schild, eine 18650-Zelle und ein 3D-gedrucktes Gehäuse. Zertifizierte Open Hardware (OSHWA AT000010); die erste Ampel ist gebaut und in Betrieb.
lead: Eine Miniatur-Verkehrsampel mit Akku und kleinem E-Ink-Schild. Open Hardware – und die erste ist gebaut.
menus:
  main:
    weight: 20
---

> **In Entwicklung – Stand: Dezember 2026.** Die erste Ampel ist gebaut und in Betrieb: die erste Platine im ersten Druck des Gehäuses, mit allen drei Lampen, dem E-Ink-Schild und dem Akkustand, seit 15. Dezember 2026 am Stiegengeländer. Eine zweite läuft ebenfalls. Eine Akkuladung reicht geschätzt drei bis vier Wochen; gemessen ist bisher eine gealterte Zelle mit zwölf Tagen. Wer keine Ampel hat, kann eine smarte Lampe in Home Assistant einspringen lassen.

## Die Ampel

- **Drei Kammern** – Rot, Gelb und Grün, wie im Straßenverkehr. Einfarbige LEDs, dimmbar, lesbar vom Ende eines langen Gangs.
- **ESP32-C6** mit WLAN und MQTT. Die Verbindung bleibt bestehen, während das Funkmodul zwischen den Beacons schläft; eine Änderung erreicht die Ampel in etwa einer Sekunde.
- **1,54″-E-Ink-Schild**, 200 × 200 Pixel: bis wann, warum, wann du wieder frei bist, Akku. Der Hub rendert es, die Ampel zeigt es nur an.
- **18650-Zelle** mit Zellenschutz, Ladeelektronik mit Power-Path und Akkuanzeige; **USB-C** zum Laden und für Dauerstrom.
- **3D-gedrucktes Gehäuse** (OpenSCAD) in Form einer Miniatur-Ampel mit Schirmen, etwa 45 × 206 × 45 mm, ohne Stützen gedruckt. Ein Magnetfuß und eine Magnet-Seitenplatte halten es an Stahlpfosten, Geländern und Türzargen; eine abnehmbare Wandhalterung ist geplant.
- **Platine** (PCB v1): 41 × 191,5 mm, vier Lagen, in KiCad entworfen und von JLCPCB bestückt. Sie ist die Rückwand der drei Kammern, die LEDs sitzen direkt hinter den Linsen.

{{< screenshot class="wide" src="images/pcb-v1-front.png" alt="Die Vorderseite der Platine, wie der Fertiger sie rendert, auf der Seite liegend: eine lange schwarze Platine mit einer LED pro Lampe, beschriftet mit 423 Locked, 429 Too Many Requests und 200 OK, dem Lichtsensor am Rand und der Buchse für das E-Ink-Schild" caption="PCB v1, Vorderseite, wie der Fertiger sie rendert – das Antennen-Ende links. Die Lampen sind mit dem beschriftet, was sie in HTTP antworten: 423 Locked, 429 Too Many Requests, 200 OK." >}}

## Die erste Ampel

Die erste Platine ist am 15. Dezember 2026 gekommen. Mit von Hand eingelötetem Zellenhalter und E-Ink-Buchse lief sie noch am selben Nachmittag, und am Abend saß sie im ersten Druck des Gehäuses.

{{< gallery >}}
{{< screenshot src="images/pcb-v1-bench.jpg" alt="Die erste bestückte Platine am Tisch: das E-Ink-Modul an seinem achtadrigen Kabel, ein USB-C-Kabel an der Unterkante, daneben eine 18650-Zelle" caption="Am Tisch: die Platine, das E-Ink-Schild am Kabel, USB-C und die Zelle." >}}
{{< screenshot src="images/pcb-v1-lamps.jpg" alt="Die Platine in der Hand, alle drei Lampen leuchten: Rot bei 423 Locked, Gelb bei 429 Too Many Requests, Grün bei 200 OK" caption="Der Lampentest: 423 Locked, 429 Too Many Requests, 200 OK." >}}
{{< screenshot src="images/pcb-v1-in-shell.jpg" alt="Das Gehäuse von hinten ohne Deckel: die Platine als Rückwand der Kammern, eine 18650-Zelle im Halter, die USB-C-Buchse unten" caption="Im Gehäuse: Die Platine ist die Rückwand der drei Kammern." >}}
{{< screenshot src="images/light-desk.jpg" alt="Die fertige Ampel liegt am Tisch, von vorne gesehen: drei Linsen mit konzentrischen Ringen, die grüne leuchtet, das E-Ink-Schild zeigt Herein bis Mittwoch 08:00" caption="Zugeschraubt und in Betrieb: Grün, „Herein · bis Mi 08:00“." >}}
{{< /gallery >}}

Was der erste Aufbau gezeigt hat: Der Lichtsensor bekommt durch sein kleines Loch zu wenig Licht, deshalb dimmen die Lampen vorerst nie unter 60 %; zwei Arten von Schraubenlöchern waren für die vorhandenen Schrauben zu seicht; und die Platine muss mit dem USB-C-Ende voran hinein. Das alles steht für den nächsten Druck im Modell und in der Doku.

## Firmware

ESP-IDF in C, gebaut für Akkubetrieb. Sie läuft auf der ersten Ampel und auf dem Steckbrett-Prototyp: die Lampen mit den Warnphasen, das E-Ink-Schild, der Lichtsensor, die Akkuanzeige und ein eigenes Gerät in Home Assistant. Fallen Hub oder Netzwerk aus, blinkt die Ampel von selbst gelb, und ein Watchdog bringt sie wieder online.

Ist niemand im Büro, schläft die Ampel und schaut alle zwei Minuten nach, was der Hub sagt. Neue Firmware kommt drahtlos, auf Knopfdruck in Home Assistant, mit automatischem Rollback, falls die neue Version den Hub nicht findet. Die erste Installation läuft [im Browser]({{< relref "flash" >}}) über USB, samt WLAN-Einrichtung. Für Aufbauten mit Netzteil gibt es ein ESPHome-Beispiel – ein beliebiger ESP32 mit drei LEDs, dieselben Muster, dieselbe Störungsanzeige.

## Steckbrett-Prototyp

{{< gallery >}}
{{< screenshot src="images/breadboard-v1.jpg" alt="Der Steckbrett-Prototyp: ein ESP32-C6-Board, drei LEDs mit Transistoren, ein kleiner Lichtsensor und das 1,54-Zoll-E-Ink-Schild mit Working until 19:41" caption="Stufe 1 über USB: Gelb für „arbeite“, und das E-Ink-Schild sagt, bis wann." >}}
{{< screenshot src="images/breadboard-v2.jpg" alt="Der Steckbrett-Prototyp von oben, betrieben mit einer 18650-Zelle: die grüne Lampe leuchtet, das E-Ink-Schild zeigt Come in until 19:00 und den Akku bei 64 Prozent, daneben Zellenhalter, Schutzmodul, Ladeelektronik und Spannungswandler" caption="Stufe 2 mit einer 18650-Zelle: Grün, „Come in · until 19:00“, Akku bei 64 %." >}}
{{< /gallery >}}

Stufe 1 läuft über USB (LEDs, E-Ink, Lichtsensor), Stufe 2 mit einer 18650-Zelle (Schutzschaltung, Ladeelektronik, Akkuanzeige). An der Zelle zieht der Prototyp mit verbundenem WLAN und einer leuchtenden Lampe etwa 10 mA.

{{< video src="/video/wiring.mp4" poster="/video/wiring.jpg" caption="Den Steckbrett-Prototyp in 13 Schritten verdrahten, ohne Ton (englisch). Stufe 2 mit den Standardteilen, einem TP4056-Modul und einem TPS63020 – samt Umlöten der Lötbrücke von 4,2 V auf 3,3 V. Pin-Tabellen und alle Schritte als Text: [docs/wiring.md](https://github.com/padalton/doormutex/blob/main/docs/wiring.md)." >}}

Mit den alternativen Teilen für Stufe 2 bleibt die Verdrahtung gleich, nur die Platinen sehen anders aus:

{{< video src="/video/wiring-pololu.mp4" poster="/video/wiring-pololu.jpg" caption="Dieselben 13 Schritte mit einer einfachen Schutzplatine und dem Pololu S7V8F3 (fest auf 3,3 V, ohne Lötbrücke), ohne Ton (englisch)." >}}

## Fahrplan

1. **Steckbrett-Prototyp** – erledigt: Firmware, LEDs, E-Ink und Lichtsensor über USB, danach Akkubetrieb mit einer 18650-Zelle.
2. **Platine und Gehäuse v1** – die erste Ampel ist gebaut und in Betrieb. Als Nächstes: die Akkulaufzeit mit neuen Zellen messen, mehr Licht für den Lichtsensor und ein zweiter Druck mit dem, was der erste gezeigt hat.
3. **Feinschliff** – Tiefschlaf, Web-Flasher und drahtlose Updates sind da. Die erste volle Entladung dauerte zwölf Tage, mit einer gealterten Zelle; hochgerechnet auf eine gute sind es drei bis vier Wochen.
4. **Release** – die Ampel ist seit Dezember 2026 zertifizierte Open-Source-Hardware: [AT000010](https://certification.oshwa.org/at000010.html) im Verzeichnis der Open Source Hardware Association.

{{< oshwa alt="Zertifizierungszeichen der OSHWA: OSHW AT000010" >}}

Auf GitHub (englisch): die [Teileliste für das Steckbrett](https://github.com/padalton/doormutex/blob/main/docs/breadboard.md), die [Platine](https://github.com/padalton/doormutex/blob/main/hardware/README.md) mit ihrem Review und den Kosten, das [Gehäuse](https://github.com/padalton/doormutex/blob/main/enclosure/README.md) und die [Firmware](https://github.com/padalton/doormutex/blob/main/firmware/README.md).
