---
title: FAQ
description: "Kurze Antworten zu DoorMutex, der Open-Source-Ampel fürs Homeoffice: was man braucht, auf welchen Systemen sie läuft, ob man sie kaufen kann, Datenschutz, Akkulaufzeit."
lead: Kurze Antworten auf das, was zuerst gefragt wird.
menus:
  main:
    weight: 35
layout: faq
# One entry per question. The page and its structured data (FAQPage) are both
# built from this list, so they can never say different things.
questions:
  - q: "Was ist DoorMutex?"
    a: "DoorMutex ist ein Open-Source-Statuslicht für alle, die zu Hause arbeiten – auch Busy Light, Besetzt-Anzeige oder „On Air“-Lampe genannt. Es ist als kleine Verkehrsampel gebaut: Rot heißt bitte nicht stören, Gelb heißt am Arbeiten, Grün heißt herein, Aus heißt niemand da. Den Zustand erkennt es selbst an Mikrofon, Kamera, Google Kalender, Arbeitszeit und Bildschirmsperre und zeigt ihn der Familie an der Tür oder am Ende des Gangs. Software und Hardware sind offen, und alles läuft zu Hause."
  - q: "Woher weiß es, dass ich in einem Gespräch bin?"
    a: "Ein kleines Programm am Desktop, der Companion, beobachtet, ob Mikrofon oder Kamera in Verwendung sind. Das funktioniert mit jeder App – Meet, Zoom, Teams, Signal, ein Browser-Tab –, weil es das System fragt und nicht die App. Es meldet nur Ja oder Nein, nie Ton oder Bild. Dazu kennt der Hub deinen Kalender und deine Arbeitszeit, und die Bildschirmsperre verrät ihm, dass du weg bist."
  - q: "Brauche ich die Hardware?"
    a: "Nein. Die Software läuft schon heute ohne die DoorMutex-Ampel. Der Zustand ist in der Web-App, im KDE-Widget, auf einem Stream Deck und auf Handys zu sehen, und eine smarte Lampe in Home Assistant kann für die Ampel einspringen. Wer gern lötet: Mit dem ESPHome-Beispiel funktioniert jeder ESP32 mit drei LEDs."
  - q: "Kann ich die Ampel kaufen?"
    a: "Nein. DoorMutex ist ein nicht kommerzielles Projekt und verkauft nichts. Die Ampel ist Open Hardware, zertifiziert von der Open Source Hardware Association (AT000010): Die Platine ist für die Bestückung bei JLCPCB ausgelegt, das Gehäuse für den 3D-Drucker. Stand Dezember 2026 sind zwei Ampeln gebaut und in Betrieb, aber noch nicht in allem getestet – wer eine bauen will, wartet am besten auf das Release."
  - q: "Läuft es unter Windows oder macOS?"
    a: "Teilweise. Den Desktop-Companion, der Mikrofon, Kamera und Bildschirmsperre erkennt, gibt es nur für Linux (entwickelt auf KDE Plasma 6 mit PipeWire). Ohne ihn funktionieren Kalender, Arbeitszeit und die manuelle Steuerung trotzdem – aus jedem Browser, vom Handy oder über Home Assistant. Das Stream-Deck-Plugin wird auch für die Elgato-App unter Windows und macOS gebaut, getestet ist es bisher nur unter Linux. DoorMutex ist Open Source: Wer einen Companion für Windows oder macOS möchte, ist herzlich eingeladen, einen zu bauen und einen Pull Request zu öffnen."
  - q: "Brauche ich Home Assistant?"
    a: "Nein. Der Hub ist ein einzelner Docker-Container und läuft für sich. Home Assistant ist optional: Der Hub meldet seine Entitäten dort über MQTT an – das brauchst du für eine smarte Lampe als Ampel, für Automationen und für Sprachsteuerung über Alexa oder Google Home. Die DoorMutex-Ampel selbst spricht über einen MQTT-Broker mit dem Hub."
  - q: "Welche Kalender liest es?"
    a: "Google Kalender, mit mehreren Konten pro Person – zum Beispiel privat und Firma. Der Zugriff ist nur lesend, und der Hub fragt nicht einmal die Termintitel ab. Andere Kalender werden noch nicht unterstützt."
  - q: "Gehen meine Daten in eine Cloud?"
    a: "Nein. Der Hub läuft in deinem eigenen Netzwerk; es gibt kein Konto und keinen Server von uns. Die einzige Verbindung nach außen ist die zu Google Kalender, wenn du ihn verbindest. Die Google-Anmeldetokens liegen verschlüsselt auf deinem Hub."
  - q: "Wie lange hält der Akku?"
    a: "Rechne mit etwa drei bis vier Wochen mit einer guten 18650-Zelle mit 3000 mAh, abhängig vor allem von der Helligkeit der Lampen. Das ist eine Hochrechnung: Bei der ersten vollen Entladung hielt eine gealterte Zelle, die nur noch weniger als die Hälfte fasst, zwölf Tage. Eine Messung mit neuen Zellen folgt. Mit einem USB-Kabel läuft die Ampel dauerhaft, und die Zelle wird zur Reserve."
  - q: "Können mehrere Personen einen Hub nutzen?"
    a: "Ja. Jede Person oder jeder Raum bekommt ein Profil mit eigenen Regeln, Kalendern, eigener Ampel und eigenen Tokens. Der Raum-Modus ist für Räume ohne PC – zum Beispiel das Zimmer eines Teenagers – und wird per Handy, Web-App oder Home Assistant gesteuert."
  - q: "Ist das ein KI-generiertes Projekt?"
    a: "Nein. DoorMutex wird von einem Softwareentwickler mit langjähriger Erfahrung entwickelt, der KI als Werkzeug einsetzt – Agentic Development, kein Vibe-Coding. Die Idee, die Funktionen und jede Entscheidung stammen von einem Menschen; das Entscheidungslog im README hält jede mit ihrer Begründung fest. Was dabei entsteht, wird an den Maßstäben jedes sorgfältigen Projekts gemessen: Tests und CI für jede Komponente, ein API-Vertrag, ein Review der Schaltung gegen die Datenblätter, bevor die erste Platine bestellt wurde."
  - q: "Warum der Name?"
    a: "In der Programmierung sorgt ein Mutex dafür, dass immer nur einer einen kritischen Abschnitt betritt. DoorMutex macht das für eine Tür."
---
