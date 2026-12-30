---
title: Features
description: What the DoorMutex busy light detects on its own, how you control it – KDE widget, Stream Deck, web app, iPhone, Android, Home Assistant – and how one hub serves several lights.
lead: DoorMutex knows most of the time on its own whether you can be disturbed. When it doesn't, a tap is enough.
menus:
  main:
    weight: 10
---

## Detected automatically

- **Microphone and camera.** The Linux desktop companion watches PipeWire and the camera devices, so every call app counts – Meet, Zoom, Teams, Signal, anything. The light turns red after ten seconds and stays red for two minutes after the call.
- **Google Calendar.** Several accounts per person, for example private and work. Video calls (Meet, Zoom, Teams, Webex, Jitsi links) turn the light red, focus time and other events yellow, and "maybe" or unanswered invitations yellow. An all-day out-of-office event is a day off. You choose the light per kind of event in the web app.
- **Working hours.** A weekly plan with Austrian public holidays and your own days off makes the light yellow.
- **Screen lock, shutdown and suspend** turn the light off. A meeting where you only listen stays red, even when the screen locks itself.

## Control from anywhere

- **KDE Plasma 6 widget:** state, reason and "until when"; set red, yellow, green or off for a while; pomodoro; a message for the e-ink sign; today's plan as a coloured bar.
- **Web app:** built into the hub and installable on a phone's home screen: the light, today's plan, the settings and a preview of the e-ink sign. A new phone is added with a QR code. English and German, more languages welcome.
- **iPhone:** the web app plus Apple Shortcuts – Siri, the Action Button, or a Focus mode that switches the light. No App Store app needed.
- **Android:** the web app with shortcuts on its icon, the open-source app *HTTP Shortcuts* for home-screen widgets and Quick Settings tiles, and Tasker or MacroDroid to follow the phone's Do Not Disturb. A native app with home-screen widgets that show every light at a glance – [DoorMutex for Android](https://github.com/padalton/doormutex-android) – is in a closed test on Google Play.
- **Desktop notifications** on every change, with a button to go back to automatic.
- **Stream Deck:** lamp keys that light up with the light and switch it, automatic, the status with until when, and a pomodoro. One plugin for OpenDeck on Linux and the Elgato app on Windows and macOS.

{{< gallery >}}
{{< screenshot src="images/web-now.png" alt="The web app on a phone: the traffic light shows red, Do not disturb until 12:00, with buttons for red, yellow, green, off and auto, and a preview of the e-ink sign" caption="Web app: the current state, quick buttons and the e-ink sign as the light shows it." >}}
{{< screenshot src="images/web-day.png" alt="The web app's day view: today as a coloured bar with green, yellow and red blocks and the same as a list" caption="Today's plan from calendar and working hours." >}}
{{< screenshot src="images/web-settings.png" alt="The web app's settings: a light per kind of calendar event, the warning timing, the pomodoro colour, the language of the e-ink sign and a form to add a phone" caption="Settings: a light per kind of event, warning timing – and adding a phone, which only looks by default." >}}
{{< screenshot src="images/widget-popup.png" alt="The KDE Plasma widget's popup: do not disturb until 14:00, camera in use, with override and pomodoro buttons" caption="KDE Plasma widget: state, reason, override and pomodoro." >}}
{{< screenshot src="images/widget-and-light.jpg" alt="The light held in front of a screen with the KDE widget: both show green, the widget says Herein (come in) until Thu 08:00, the e-ink sign Come in until Thu 08:00" caption="The widget and the light: the same state on the screen and at the door." >}}
{{< screenshot src="images/streamdeck-keys.png" alt="Six Stream Deck keys: the red lamp lit, yellow and green dark; the status &quot;Do not disturb until 09:28&quot;; a pomodoro tomato with 24:22 left; a small traffic light marked Auto" caption="Stream Deck in OpenDeck: the lamps, the status, a pomodoro and automatic." >}}
{{< /gallery >}}

## Manual settings end by themselves

Set a colour for 15 minutes up to 2 hours, until the event ends, until the end of the work day, until the next automatic change – or explicitly indefinitely. "Auto" goes back to what DoorMutex detects. Nobody has to remember to switch the light back.

## Pomodoro

25/5 or 50/10: red while you work – or yellow, if you prefer – and green during the breaks.

## Several lights, one hub

Each person gets a profile with their own rules, calendars, light and access tokens. **Room mode** is for everyone without a PC: a teenager's room, the parents' bedroom. It is controlled by phone, the web app or Home Assistant – and through Home Assistant by voice with Alexa or Google Home. A phone's token only controls its own profile: the teenager's phone can't switch the office light. A token can also be read-only – for the phone on the couch or a tablet in the kitchen that should show the light but never switch it.

## Smart home

- **Home Assistant via MQTT discovery:** state, events, the current and the next free slot, battery – and per profile an entity to set the light and one for the e-ink message.
- **Matter over Wi-Fi:** planned, uncertified – for Apple Home, Google Home and Alexa without Home Assistant.

## How it differs from a busy light

Busy lights such as Luxafor or Kuando, PresenceLight and the many "on air" lamps mostly show one thing at the desk: in a call, yes or no. DoorMutex is made for the family. It is a traffic light you can read from the end of the hallway, it says until when, it combines several sources by rules instead of mirroring one app, it shows a fault when it can no longer be trusted – and it is open hardware that runs on a battery.

Details are in the [README on GitHub](https://github.com/padalton/doormutex#readme). Short answers: [FAQ]({{< relref "faq" >}}).
