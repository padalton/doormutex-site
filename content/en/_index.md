---
title: DoorMutex
description: "DoorMutex is an open-source busy light for the home office, built as a small traffic light: red, yellow or green from microphone, camera, calendar and screen lock – so the family knows whether to come in."
seoTitle: "DoorMutex – an open-source busy light for the home office"
headline: A traffic light for the home office.
lead: "From the hallway, the family can see whether it's worth coming in. DoorMutex detects it on its own – from microphone, camera, calendar and screen lock – and you can override it at any time."
actions:
  - label: How it works
    url: /features/
    primary: true
  - label: Get started
    url: /get-started/
  - label: Source on GitHub
    url: https://github.com/padalton/doormutex
signals:
  - light: red
    name: Red – do not disturb
    text: A meeting or a call. Please don't come in.
  - light: yellow
    name: Yellow – working
    text: Come in if it's important.
  - light: green
    name: Green – come in
    text: Nothing going on. Come on in!
  - light: off
    name: Off – not here
    text: The PC is locked or off. Nobody's in the office.
---

{{< gallery >}}
{{< screenshot src="images/light-stairwell.jpg" alt="The first DoorMutex light on a white stair railing: a black miniature traffic light with the green lamp lit, the e-ink sign below it showing Herein, until Wednesday 08:00, nothing planned" caption="The first light, on the stair railing since December 2026: green, and “Herein” (come in) on the sign." >}}
{{< screenshot src="images/light-stairwell-side.jpg" alt="The same light seen from the side: three lamps under their visors, the enclosure held on the railing post by a magnet plate" caption="Magnets hold it on the steel railing – no screws, no cable." >}}
{{< /gallery >}}

## How the light decides

Every source makes a claim, and the strongest one wins:

1. **Microphone or camera in use → red.** This beats everything, even a manual setting: a spontaneous call turns the light red at once.
2. **PC locked, shut down or suspended → off.** The desktop companion signs off. If it goes silent without a goodbye, the light shows a fault.
3. **Set by hand or pomodoro.** From the KDE widget, a Stream Deck, the web app, a phone or Home Assistant. A manual setting always ends: after a duration, with the event, at the end of the work day, at the next automatic change – or only when you explicitly said "indefinitely".
4. **Calendar → red or yellow.** Video calls are red; focus time and other events are yellow, and so are invitations you answered with "maybe".
5. **Working hours → yellow,** with Austrian public holidays and your own days off.
6. **Otherwise → green.**

The position of the lamp tells the meaning, just like on the road: red on top, yellow in the middle, green at the bottom – readable even if you can't tell the colours apart.

## Warning phases, as on the road

The phases follow the Austrian road traffic regulations (StVO § 38):

| Light | Phase | When |
|---|---|---|
| green blinking | last call | a meeting starts soon |
| red / yellow alternating | last call from yellow | a meeting starts soon, and the light is yellow |
| red + yellow | ending soon | the meeting ends, yellow or green follows |
| yellow blinking | fault | hub or Wi-Fi gone, or the PC went silent without signing off |

By default the phases last seconds, like at a crossing. Per phase you can switch to a real warning with a lead time instead, for example three or five minutes.

## The e-ink sign

A small 1.54″ e-ink display below the light adds the small print: **absolute times instead of a countdown** – "until 15:00" – the reason, such as "video call" or "camera in use", when you are free again, a short message of your own, and the battery level. Because the content only changes with the state, it needs no power while idle. Event titles are never shown.

{{< gallery >}}
{{< screenshot src="images/eink-video-call-en.png" alt="E-ink sign: Do not disturb, until 15:00, video call, free from 15:00" caption="A video call from the calendar." >}}
{{< screenshot src="images/eink-message-de.png" alt="E-ink sign in German with a message and the battery level" caption="With a message and the battery level – the sign speaks English or German." >}}
{{< screenshot src="images/eink-fault-en.png" alt="E-ink sign: fault, the PC companion is not responding" caption="A fault: the desktop companion went silent." >}}
{{< /gallery >}}

## Private by design

- **It runs at home.** A small hub runs in your own network. There is no cloud service and no account with us.
- **Read-only calendar access.** The only external connection is the Google Calendar API. The hub doesn't even request event titles.
- **No audio, no video.** The desktop companion reports yes/no signals such as "microphone in use", never what is said or shown.
- **Encrypted tokens.** Google sign-in tokens are stored encrypted on your hub and never leave it.

## Status

*As of December 2026.* The software runs today and has releases: the hub with its web app, the Linux desktop companion, the KDE widget and the Stream Deck plugin. An Android app with home-screen widgets is in a closed test.

The first light is built: the circuit board arrived in December 2026, went into its 3D-printed enclosure the same day and now hangs on the stair railing – see [Hardware]({{< relref "hardware" >}}). A second one is in use as well. A charge lasts an estimated three to four weeks, and what the build showed goes into the next print. If you have no light yet, a smart lamp in Home Assistant can stand in for it.

[Follow the project on GitHub](https://github.com/padalton/doormutex) – everything is [open source and open hardware]({{< relref "open-source" >}}).

{{< badge label="OpenSSF Best Practices" value="passing" href="https://www.bestpractices.dev/projects/18253" >}} {{< badge label="REUSE" value="compliant" href="https://api.reuse.software/info/github.com/padalton/doormutex" >}} {{< badge label="OSHWA certified" value="AT000010" href="https://certification.oshwa.org/at000010.html" >}}
