---
title: Hardware
description: The DoorMutex light – ESP32-C6, three chambers, a 1.54″ e-ink sign, an 18650 cell and a 3D-printed enclosure. Open hardware; the prototype runs, the first circuit boards are ordered.
lead: A miniature traffic light, battery-powered, with a small e-ink sign. Open hardware – a working prototype, with the first circuit boards on their way.
menus:
  main:
    weight: 20
---

> **In development – as of December 2026.** The breadboard prototype runs, on USB and on an 18650 cell: all three lamps with the hub's state, the e-ink sign with the battery level, and brightness that follows the room. The first circuit boards were ordered in November 2026 and are being manufactured; the enclosure is modelled around them. Until the light is ready, a smart lamp in Home Assistant can stand in for it.

## The light

- **Three chambers** – red, yellow and green, like on the road. Single-colour LEDs, dimmable, readable from the end of a long hallway.
- **ESP32-C6** with Wi-Fi and MQTT. The connection stays up while the radio sleeps between beacons, so a change reaches the light within about a second.
- **1.54″ e-ink sign**, 200 × 200 pixels: until when, why, when you are free again, battery. The hub renders it; the light only shows it.
- **18650 cell** with cell protection, a charger with power path and a fuel gauge; **USB-C** for charging and for permanent power.
- **3D-printed enclosure** (OpenSCAD) shaped like a miniature traffic light with visors, about 45 × 206 × 45 mm, printed without supports. A magnet foot and a magnet side plate hold it on steel posts, railings and door frames; a removable wall mount is planned.
- **Circuit board** (PCB v1): 41 × 191.5 mm, four layers, designed in KiCad and assembled by JLCPCB. It is the back wall of the three chambers, with the LEDs right behind the lenses.

{{< screenshot class="wide" src="images/pcb-v1-front.png" alt="The front of the circuit board as the manufacturer renders it, lying on its side: a long black board with one LED per lamp, labelled 423 Locked, 429 Too Many Requests and 200 OK, the light sensor at the edge and the socket for the e-ink sign" caption="PCB v1, front, as the manufacturer renders it – the antenna end on the left. The lamps are labelled by what they answer in HTTP: 423 Locked, 429 Too Many Requests, 200 OK." >}}

## Firmware

ESP-IDF in C, built for battery operation. It runs on the prototype today: the lamps with the warning phases, the e-ink sign, the light sensor, the fuel gauge, and its own device in Home Assistant. If the hub or the network goes away, the light blinks yellow on its own, and a watchdog brings it back online.

Still to come: deep sleep while nobody is in the office, flashing and Wi-Fi setup in the browser (ESP Web Tools; Wi-Fi setup with Improv over USB works already), and updates over the air with automatic rollback. For builds on mains power there is an ESPHome example – any ESP32 with three LEDs, same patterns, same failsafe.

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
2. **Circuit board and enclosure v1** – the boards are ordered and being manufactured. Next: soldering the cell holder and the e-ink socket by hand, the first power-up, the firmware changes for the board, and printing the enclosure around it.
3. **Polish:** battery life (deep sleep), web flasher, updates over the air.
4. **Release** – with OSHWA certification.

On GitHub: the [breadboard parts list](https://github.com/padalton/doormutex/blob/main/docs/breadboard.md), the [circuit board](https://github.com/padalton/doormutex/blob/main/hardware/README.md) with its review and what it cost, the [enclosure](https://github.com/padalton/doormutex/blob/main/enclosure/README.md) and the [firmware](https://github.com/padalton/doormutex/blob/main/firmware/README.md).
