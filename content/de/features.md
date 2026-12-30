---
title: Funktionen
slug: funktionen
description: Was die Homeoffice-Ampel DoorMutex selbst erkennt, wie du sie steuerst – KDE-Widget, Stream Deck, Web-App, iPhone, Android, Home Assistant – und wie ein Hub mehrere Ampeln bedient.
lead: Meistens weiß DoorMutex selbst, ob du gestört werden darfst. Wenn nicht, reicht ein Tipp.
menus:
  main:
    weight: 10
---

## Automatisch erkannt

- **Mikrofon und Kamera.** Der Linux-Desktop-Companion beobachtet PipeWire und die Kamerageräte, deshalb zählt jede Call-App – Meet, Zoom, Teams, Signal, egal. Nach zehn Sekunden wird die Ampel rot und bleibt es noch zwei Minuten nach dem Gespräch.
- **Google Kalender.** Mehrere Konten pro Person, zum Beispiel privat und Firma. Videocalls (Links zu Meet, Zoom, Teams, Webex, Jitsi) machen die Ampel rot, Fokuszeit und andere Termine gelb, „vielleicht“ oder unbeantwortete Einladungen gelb. Ein ganztägiger Abwesenheitstermin ist ein freier Tag. Welche Farbe welche Terminart bekommt, stellst du in der Web-App ein.
- **Arbeitszeit.** Ein Wochenplan mit österreichischen Feiertagen und eigenen freien Tagen macht die Ampel gelb.
- **Bildschirmsperre, Herunterfahren und Standby** schalten die Ampel aus. Ein Meeting, in dem du nur zuhörst, bleibt rot, auch wenn sich der Bildschirm von selbst sperrt.

## Steuern von überall

- **KDE-Plasma-6-Widget:** Zustand, Grund und „bis wann“; Rot, Gelb, Grün oder Aus für eine Weile setzen; Pomodoro; eine Nachricht fürs E-Ink-Schild; der heutige Tag als farbiger Balken.
- **Web-App:** im Hub eingebaut und auf dem Homescreen des Handys installierbar: die Ampel, der heutige Tag, die Einstellungen und eine Vorschau des E-Ink-Schilds. Ein neues Handy kommt per QR-Code dazu. Englisch und Deutsch, weitere Sprachen willkommen.
- **iPhone:** die Web-App plus Apple-Kurzbefehle – Siri, die Aktionstaste oder ein Fokus, der die Ampel schaltet. Keine App aus dem App Store nötig.
- **Android:** die Web-App mit Kurzbefehlen am App-Symbol, die Open-Source-App *HTTP Shortcuts* für Homescreen-Widgets und Schnelleinstellungs-Kacheln, und Tasker oder MacroDroid, damit die Ampel dem „Bitte nicht stören“ des Handys folgt. Eine native App mit Homescreen-Widgets, die alle Ampeln auf einen Blick zeigen – [DoorMutex für Android](https://github.com/padalton/doormutex-android) –, ist im geschlossenen Test bei Google Play.
- **Desktop-Benachrichtigungen** bei jeder Änderung, mit einem Knopf zurück auf Automatik.
- **Stream Deck:** Lampen-Tasten, die mit der Ampel leuchten und sie schalten, Automatik, der Zustand mit „bis wann“ und ein Pomodoro. Ein Plugin für OpenDeck unter Linux und die Elgato-App unter Windows und macOS.

{{< gallery >}}
{{< screenshot src="images/web-now.png" alt="Die Web-App am Handy: Die Ampel zeigt Rot, Do not disturb until 12:00, darunter Knöpfe für Rot, Gelb, Grün, Aus und Auto und eine Vorschau des E-Ink-Schilds" caption="Web-App: der aktuelle Zustand, Schnellknöpfe und das E-Ink-Schild, wie die Ampel es zeigt (englische Oberfläche)." >}}
{{< screenshot src="images/web-day.png" alt="Die Tagesansicht der Web-App: der heutige Tag als farbiger Balken mit grünen, gelben und roten Abschnitten und als Liste" caption="Der heutige Tag aus Kalender und Arbeitszeit (englische Oberfläche)." >}}
{{< screenshot src="images/web-settings.png" alt="Die Einstellungen der Web-App: eine Farbe pro Terminart, das Timing der Warnphasen, die Pomodoro-Farbe, die Sprache des E-Ink-Schilds und ein Formular, um ein Handy hinzuzufügen" caption="Einstellungen: Farbe pro Terminart, Timing der Warnphasen – und ein Handy hinzufügen, das standardmäßig nur schauen darf (englische Oberfläche)." >}}
{{< screenshot src="images/widget-popup.png" alt="Das Popup des KDE-Plasma-Widgets: Do not disturb until 14:00, Kamera in Verwendung, darunter Knöpfe zum Übersteuern und für Pomodoro" caption="KDE-Plasma-Widget: Zustand, Grund, Übersteuern und Pomodoro (englische Oberfläche)." >}}
{{< screenshot src="images/widget-and-light.jpg" alt="Die Ampel in der Hand vor einem Bildschirm mit dem KDE-Widget: Beide zeigen Grün, das Widget sagt „Herein bis Thu 08:00“, das E-Ink-Schild „Come in until Thu 08:00“" caption="Das Widget und die Ampel: derselbe Zustand am Bildschirm und an der Tür." >}}
{{< screenshot src="images/streamdeck-keys.png" alt="Sechs Stream-Deck-Tasten: die rote Lampe leuchtet, Gelb und Grün sind dunkel; der Zustand „Do not disturb until 09:28“; eine Pomodoro-Tomate mit 24:22 Restzeit; eine kleine Ampel mit „Auto“" caption="Stream Deck in OpenDeck: die Lampen, der Zustand, ein Pomodoro und Automatik (englische Oberfläche)." >}}
{{< /gallery >}}

## Manuelle Einstellungen enden von selbst

Setz eine Farbe für 15 Minuten bis 2 Stunden, bis der Termin endet, bis Arbeitsende, bis zur nächsten automatischen Änderung – oder ausdrücklich unbegrenzt. „Auto“ kehrt zu dem zurück, was DoorMutex erkennt. Niemand muss daran denken, die Ampel zurückzustellen.

## Pomodoro

25/5 oder 50/10: rot, während du arbeitest – oder gelb, wenn dir das lieber ist – und grün in den Pausen.

## Mehrere Ampeln, ein Hub

Jede Person bekommt ein Profil mit eigenen Regeln, Kalendern, eigener Ampel und eigenen Zugangstokens. Der **Raum-Modus** ist für alle ohne PC: das Zimmer des Teenagers, das Schlafzimmer der Eltern. Gesteuert wird per Handy, Web-App oder Home Assistant – und über Home Assistant per Sprache mit Alexa oder Google Home. Das Token eines Handys steuert nur sein eigenes Profil: Das Handy des Teenagers kann die Büro-Ampel nicht schalten. Ein Token kann auch nur lesen dürfen – für das Handy auf der Couch oder ein Tablet in der Küche, das die Ampel zeigen, aber nie schalten soll.

## Smart Home

- **Home Assistant über MQTT-Discovery:** Zustand, Ereignisse, aktueller und nächster freier Zeitraum, Akku – und pro Profil je eine Entität zum Setzen der Ampel und für die E-Ink-Nachricht.
- **Matter über WLAN:** geplant, unzertifiziert – für Apple Home, Google Home und Alexa ohne Home Assistant.

## Was sie von einem Busy Light unterscheidet

Busy Lights wie Luxafor oder Kuando, PresenceLight und die vielen „On Air“-Lampen zeigen meist nur eines, und zwar am Schreibtisch: im Gespräch, ja oder nein. DoorMutex ist für die Familie gemacht. Es ist eine Ampel, die man vom Ende des Gangs lesen kann, sie sagt, bis wann, sie verbindet mehrere Quellen nach Regeln, statt eine App zu spiegeln, sie zeigt eine Störung, wenn man ihr nicht mehr trauen kann – und sie ist Open Hardware mit Akku.

Details stehen im [README auf GitHub](https://github.com/padalton/doormutex#readme) (englisch). Kurze Antworten: [FAQ]({{< relref "faq" >}}).
