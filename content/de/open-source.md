---
title: Open Source
description: DoorMutex ist echtes Open Source und Open Hardware – Apache-2.0, CERN-OHL-S-2.0 und CC BY-SA 4.0. Wie du beitragen und übersetzen kannst.
lead: Alles ist offen – Software, Firmware, Platine und Gehäuse.
menus:
  main:
    weight: 40
---

## Lizenzen

| Teil | Lizenz |
|---|---|
| Software und Firmware | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| Hardware und Gehäuse | [CERN-OHL-S-2.0](https://ohwr.org/cern_ohl_s_v2.txt) |
| Dokumentation und Fotos | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de) |

Die Lizenz jeder Datei ist im Repository festgehalten und wird mit [REUSE](https://reuse.software/) geprüft – im Projekt selbst und von außen durch die REUSE-API. Das Projekt trägt außerdem die Plakette „OpenSSF Best Practices“, eine Checkliste dessen, was ein sorgfältig geführtes Open-Source-Projekt tut, von Tests bis zu einem vertraulichen Weg, Sicherheitslücken zu melden.

{{< badge label="OpenSSF Best Practices" value="bestanden" href="https://www.bestpractices.dev/de/projects/18253" >}} {{< badge label="REUSE" value="konform" href="https://api.reuse.software/info/github.com/padalton/doormutex" >}}

Die Ampel ist zertifizierte Open-Source-Hardware: Die [Open Source Hardware Association](https://certification.oshwa.org/) führt Version 1.0 – die Platine mit ihrem Gehäuse – seit Dezember 2026 als [AT000010](https://certification.oshwa.org/at000010.html) in ihrem Verzeichnis.

{{< oshwa alt="Zertifizierungszeichen der OSHWA: OSHW AT000010" >}}

## Mitmachen

Ideen, Fehlermeldungen und Pull Requests sind auf [GitHub](https://github.com/padalton/doormutex) willkommen. Das README beschreibt das Projekt, seine Entscheidungen und warum sie so gefallen sind. Die [Android-App](https://github.com/padalton/doormutex-android) hat ein eigenes Repository.

## Übersetzen

Englisch zuerst, Deutsch ist dabei. Für deine Sprache brauchst du JSON-Dateien für Web-App, E-Ink-Schild und Desktop-Companion und eine `.po`-Datei für das KDE-Widget, ohne zu programmieren. Siehe [TRANSLATING.md](https://github.com/padalton/doormutex/blob/main/TRANSLATING.md).

## Diese Website

Auch der [Quellcode dieser Website](https://github.com/padalton/doormutex-site) ist offen: Code unter Apache-2.0, Texte und Bilder unter CC BY-SA 4.0. Das Ampel-Symbol und die Screenshots stammen aus dem DoorMutex-Projekt. Die Seite ist statisch, setzt keine Cookies und lädt nichts von anderen Websites. Sie führt kein JavaScript aus – außer an zwei Stellen, und dort nur Skripte von dieser Website: im [Firmware-Installationsprogramm]({{< relref "flash" >}}) und auf der Seite, die eine Google-Anmeldung an deinen eigenen Hub weiterleitet.

Das HTTP Observatory von Mozilla benotet, wie gut eine Website ihre Besucher mit dem schützt, was sie dem Browser mitgibt – nur HTTPS, keine fremden Skripte, keine Einbettung anderswo. Für doormutex.org lautet die Note A+ (Dezember 2026).

{{< badge label="Mozilla HTTP Observatory" value="A+" href="https://developer.mozilla.org/en-US/observatory/analyze?host=doormutex.org" >}}
