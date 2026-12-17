---
title: Open source
description: DoorMutex is real open source and open hardware – Apache-2.0, CERN-OHL-S-2.0 and CC BY-SA 4.0. How to contribute and translate.
lead: Everything is open – software, firmware, circuit board and enclosure.
menus:
  main:
    weight: 40
---

## Licences

| Part | Licence |
|---|---|
| Software and firmware | [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| Hardware and enclosure | [CERN-OHL-S-2.0](https://ohwr.org/cern_ohl_s_v2.txt) |
| Documentation and photos | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |

The licence of every file is recorded in the repository and checked with [REUSE](https://reuse.software/) – in the project itself and, from outside, by the REUSE API. The project also holds the OpenSSF Best Practices badge, a checklist of what a carefully run open-source project does, from tests to a private way to report vulnerabilities.

{{< badge label="OpenSSF Best Practices" value="passing" href="https://www.bestpractices.dev/projects/18253" >}} {{< badge label="REUSE" value="compliant" href="https://api.reuse.software/info/github.com/padalton/doormutex" >}}

The light is certified open source hardware: the [Open Source Hardware Association](https://certification.oshwa.org/) lists version 1.0 – the circuit board with its enclosure – as [AT000010](https://certification.oshwa.org/at000010.html) in its directory, since December 2026.

{{< oshwa alt="OSHWA certification mark: OSHW AT000010" >}}

## Contribute

Ideas, bug reports and pull requests are welcome on [GitHub](https://github.com/padalton/doormutex). The README describes the project, its decisions and why they were made. The [Android app](https://github.com/padalton/doormutex-android) has a repository of its own.

## Translate

English comes first, German is included. Adding your language takes JSON files for the web app, the e-ink sign and the desktop companion and a `.po` file for the KDE widget, no programming needed. See [TRANSLATING.md](https://github.com/padalton/doormutex/blob/main/TRANSLATING.md).

## This website

The [source of this website](https://github.com/padalton/doormutex-site) is open too: code under Apache-2.0, texts and images under CC BY-SA 4.0. The traffic-light icon and the screenshots come from the DoorMutex project. The site is static, sets no cookies and loads nothing from other websites. It runs no JavaScript – except in two places, with scripts from this website only: the [firmware installer]({{< relref "flash" >}}) and the page that relays a Google sign-in to your own hub.

Mozilla's HTTP Observatory grades how well a website protects its visitors with what it tells the browser – HTTPS only, no foreign scripts, no embedding elsewhere. For doormutex.org the grade is A+ (December 2026).

{{< badge label="Mozilla HTTP Observatory" value="A+" href="https://developer.mozilla.org/en-US/observatory/analyze?host=doormutex.org" >}}
