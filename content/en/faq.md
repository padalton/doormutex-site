---
title: FAQ
description: "Short answers about DoorMutex, the open-source busy light for the home office: what it needs, which systems it runs on, whether you can buy it, privacy, battery life."
lead: Short answers to what people ask first.
menus:
  main:
    weight: 35
layout: faq
# One entry per question. The page and its structured data (FAQPage) are both
# built from this list, so they can never say different things.
questions:
  - q: "What is DoorMutex?"
    a: "DoorMutex is an open-source busy light for people who work from home – also called a status light or an \"on air\" light. It is built as a small traffic light: red means do not disturb, yellow means working, green means come in, off means nobody is there. It detects the state on its own from microphone, camera, Google Calendar, working hours and the screen lock, and shows it to the family at the door or at the end of the hallway. Software and hardware are open, and everything runs at home."
  - q: "How does it know that I am in a call?"
    a: "A small program on the desktop, the companion, watches whether the microphone or the camera is in use. That works with every app – Meet, Zoom, Teams, Signal, a browser tab – because it asks the system, not the app. It reports only yes or no, never sound or picture. In addition the hub knows your calendar and your working hours, and the screen lock tells it that you have left."
  - q: "Do I need the hardware?"
    a: "No. The software runs today without the DoorMutex light. The state shows in the web app, the KDE widget, on a Stream Deck and on phones, and a smart lamp in Home Assistant can stand in for the light. If you like to solder, any ESP32 with three LEDs works with the ESPHome example."
  - q: "Can I buy the light?"
    a: "No. DoorMutex is a non-commercial project and sells nothing. The light is open hardware, certified by the Open Source Hardware Association (AT000010): the circuit board is designed for assembly by JLCPCB, the enclosure for a 3D printer. As of December 2026 two lights are built and in use, but not everything is tested yet – wait for the release if you want to build one."
  - q: "Does it work on Windows or macOS?"
    a: "Partly. The desktop companion, which detects microphone, camera and screen lock, exists for Linux only (built on KDE Plasma 6 with PipeWire). Without it, the calendar, the working hours and manual control still work from any browser, a phone or Home Assistant. The Stream Deck plugin is also built for Elgato's app on Windows and macOS, though it has only been tested on Linux so far. DoorMutex is open source: if you want a companion for Windows or macOS, you are welcome to build one and open a pull request."
  - q: "Do I need Home Assistant?"
    a: "No. The hub is a single Docker container and works on its own. Home Assistant is optional: the hub announces its entities there via MQTT, which is what you need for a smart lamp as the light, for automations and for voice control through Alexa or Google Home. The DoorMutex light itself talks to the hub through an MQTT broker."
  - q: "Which calendars does it read?"
    a: "Google Calendar, with several accounts per person – for example private and work. Access is read-only, and the hub does not even request event titles. Other calendars are not supported yet."
  - q: "Does my data go to a cloud?"
    a: "No. The hub runs in your own network; there is no account and no server of ours. The only outside connection is the one to Google Calendar, if you connect it. The Google sign-in tokens are stored encrypted on your hub."
  - q: "How long does the battery last?"
    a: "Expect about three to four weeks on a good 3000 mAh 18650 cell, depending mostly on how bright the lamps are. That is an estimate: in the first full discharge a worn cell, which holds less than half of that, lasted twelve days. A measurement with new cells will follow. With a USB cable the light runs permanently and the cell becomes a backup."
  - q: "Can several people use one hub?"
    a: "Yes. Every person or room gets a profile with its own rules, calendars, light and tokens. Room mode is for rooms without a PC – a teenager's room, for example – and is controlled by phone, the web app or Home Assistant."
  - q: "Is this an AI-generated project?"
    a: "No. DoorMutex is developed by a software developer with many years of experience who uses AI as a tool – agentic development, not vibe coding. The idea, the features and every decision come from a human; the README's decision log records each one with its reason. What comes out is held to the standards of any careful project: tests and CI for every component, an API contract, a review of the circuit against the data sheets before the first board was ordered."
  - q: "Why the name?"
    a: "In programming, a mutex makes sure that only one enters a critical section at a time. DoorMutex does that for a door."
---
