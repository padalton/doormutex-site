---
title: Hardware
description: The DoorMutex light – ESP32-C6, three chambers, a 1.54″ e-ink sign, an 18650 cell and a 3D-printed enclosure. Certified open hardware (OSHWA AT000010); the first light is built and in use.
lead: A miniature traffic light, battery-powered, with a small e-ink sign. Open hardware – and the first one is built.
menus:
  main:
    weight: 20
---

> **In development – as of December 2026.** The first light is built and in use: the first circuit board in the first print of the enclosure, with all three lamps, the e-ink sign and the battery level, on the stair railing since 15 December 2026. A second one is running too. A charge lasts an estimated three to four weeks; measured so far is a worn cell, with twelve days. If you have no light, a smart lamp in Home Assistant can stand in for it.

## The light

- **Three chambers** – red, yellow and green, like on the road. Single-colour LEDs, dimmable, readable from the end of a long hallway.
- **ESP32-C6** with Wi-Fi and MQTT. The connection stays up while the radio sleeps between beacons, so a change reaches the light within about a second.
- **1.54″ e-ink sign**, 200 × 200 pixels: until when, why, when you are free again, battery. The hub renders it; the light only shows it.
- **18650 cell** with cell protection, a charger with power path and a fuel gauge; **USB-C** for charging and for permanent power.
- **3D-printed enclosure** (OpenSCAD) shaped like a miniature traffic light with visors, about 45 × 206 × 45 mm, printed without supports. A magnet foot and a magnet side plate hold it on steel posts, railings and door frames; a removable wall mount is planned.
- **Circuit board** (PCB v1): 41 × 191.5 mm, four layers, designed in KiCad and assembled by JLCPCB. It is the back wall of the three chambers, with the LEDs right behind the lenses.

{{< screenshot class="wide" src="images/pcb-v1-front.png" alt="The front of the circuit board as the manufacturer renders it, lying on its side: a long black board with one LED per lamp, labelled 423 Locked, 429 Too Many Requests and 200 OK, the light sensor at the edge and the socket for the e-ink sign" caption="PCB v1, front, as the manufacturer renders it – the antenna end on the left. The lamps are labelled by what they answer in HTTP: 423 Locked, 429 Too Many Requests, 200 OK." >}}

## The first light

The first board arrived on 15 December 2026. With the cell holder and the e-ink socket soldered on by hand it ran the same afternoon, and by the evening it was in the first print of the enclosure.

{{< gallery >}}
{{< screenshot src="images/pcb-v1-bench.jpg" alt="The first assembled circuit board on the bench: the e-ink module on its eight-wire cable, a USB-C cable at the bottom edge, an 18650 cell beside it" caption="On the bench: the board, the e-ink sign on its cable, USB-C and the cell." >}}
{{< screenshot src="images/pcb-v1-lamps.jpg" alt="The circuit board held in a hand with all three lamps lit: red at 423 Locked, yellow at 429 Too Many Requests, green at 200 OK" caption="The lamp test: 423 Locked, 429 Too Many Requests, 200 OK." >}}
{{< screenshot src="images/pcb-v1-in-shell.jpg" alt="The enclosure from behind with the cover off: the circuit board as the back wall of the chambers, an 18650 cell in its holder, the USB-C socket at the bottom" caption="In the enclosure: the board is the back wall of the three chambers." >}}
{{< screenshot src="images/light-desk.jpg" alt="The finished light lying on a desk, seen from the front: three lenses with concentric rings, the green one lit, the e-ink sign showing Herein until Wednesday 08:00" caption="Closed and running: green, “Herein · until Wed 08:00”." >}}
{{< /gallery >}}

What the first build showed: the light sensor gets too little light through its pinhole, so for now the lamps never dim below 60 %; two kinds of screw holes were too shallow for the screws at hand; and the board has to go in USB-C end first. All of it is in the model and the documentation for the next print.

## Firmware

ESP-IDF in C, built for battery operation. It runs on the first light and on the breadboard prototype: the lamps with the warning phases, the e-ink sign, the light sensor, the fuel gauge, and its own device in Home Assistant. If the hub or the network goes away, the light blinks yellow on its own, and a watchdog brings it back online.

While nobody is in the office the light sleeps and looks every two minutes what the hub says. New firmware comes over the air, at the press of a button in Home Assistant, with an automatic rollback if the new version does not find the hub. The first installation runs [in the browser]({{< relref "flash" >}}) over USB, Wi-Fi setup included. For builds on mains power there is an ESPHome example – any ESP32 with three LEDs, same patterns, same failsafe.

## Breadboard prototype

{{< gallery >}}
{{< screenshot src="images/breadboard-v1.jpg" alt="The breadboard prototype: an ESP32-C6 board, three LEDs with transistors, a small light sensor and the 1.54-inch e-ink sign showing Working until 19:41" caption="Stage 1 on USB: yellow for working, and the e-ink sign says until when." >}}
{{< screenshot src="images/breadboard-v2.jpg" alt="The breadboard prototype seen from above, running on an 18650 cell: the green lamp lit, the e-ink sign showing Come in until 19:00 with the battery at 64 percent, beside it the cell holder, protection module, charger and voltage converter" caption="Stage 2 on an 18650 cell: green, “Come in · until 19:00”, battery at 64 %." >}}
{{< /gallery >}}

Stage 1 runs on USB (LEDs, e-ink, light sensor), stage 2 on an 18650 cell (protection, charger, fuel gauge). On the cell, with Wi-Fi connected and one lamp lit, the prototype draws about 10 mA.

{{< video src="/video/wiring.mp4" poster="/video/wiring.jpg" caption="Wiring the breadboard prototype in 13 steps, no sound. Stage 2 with the default parts, a TP4056 module and a TPS63020 – including how to move its solder jumper from 4.2 V to 3.3 V. Pin tables and every step as text: [docs/wiring.md](https://github.com/padalton/doormutex/blob/main/docs/wiring.md)." >}}

With the alternative parts for stage 2 the wiring stays the same, only the boards look different:

{{< video src="/video/wiring-pololu.mp4" poster="/video/wiring-pololu.jpg" caption="The same 13 steps with a bare protection board and the Pololu S7V8F3 (fixed at 3.3 V, no jumper), no sound." >}}

## Roadmap

1. **Breadboard prototype** – done: firmware, LEDs, e-ink and light sensor on USB, then battery operation on an 18650 cell.
2. **Circuit board and enclosure v1** – the first light is built and in use. Next: measuring the battery life on new cells, more light for the light sensor, and a second print with what the first one showed.
3. **Polish** – deep sleep, the web flasher and updates over the air are in. The first full discharge took twelve days, on a worn cell; scaled to a good one that is three to four weeks.
4. **Release** – the light is certified open source hardware since December 2026: [AT000010](https://certification.oshwa.org/at000010.html) in the directory of the Open Source Hardware Association.

{{< oshwa alt="OSHWA certification mark: OSHW AT000010" >}}

On GitHub: the [breadboard parts list](https://github.com/padalton/doormutex/blob/main/docs/breadboard.md), the [circuit board](https://github.com/padalton/doormutex/blob/main/hardware/README.md) with its review and what it cost, the [enclosure](https://github.com/padalton/doormutex/blob/main/enclosure/README.md) and the [firmware](https://github.com/padalton/doormutex/blob/main/firmware/README.md).
