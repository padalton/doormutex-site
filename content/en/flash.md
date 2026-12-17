---
title: Install the firmware
description: Write the DoorMutex light's firmware over USB from your browser and give it your Wi-Fi – no toolchain to install.
lead: For the first installation, and for a light that no longer starts. A light that runs updates itself over Wi-Fi.
layout: flash
---

This page writes firmware **{{< firmware-version >}}** to a light over USB and hands it your Wi-Fi. The files are the ones from the [release](https://github.com/padalton/doormutex/releases/tag/v{{< firmware-version >}}); this site refuses to build if one of them differs from the checksum noted for it.

## You need

- a light with **PCB v1**, or the **breadboard build** with an ESP32-C6-DevKitC-1 (its port marked *USB*, not *UART*),
- a USB-C cable that carries data,
- **Chrome or Edge on a computer**. Firefox and Safari have no Web Serial.

## Install

{{< flash board="pcb-v1" >}}Install on a light with PCB v1{{< /flash >}}

{{< flash board="devkit" >}}Install on the breadboard build{{< /flash >}}

1. **A new board: download mode first.** A board that has never been flashed restarts every few seconds, and its port comes and goes with it. Hold **BOOT**, press **RESET** briefly, let go of BOOT – both are labelled on the back of PCB v1 (on the DevKit: *BOOT* and *RST*). The port then stays. A light that has run before skips this step.
2. Click the button for your board and pick the port **USB JTAG/serial debug unit**.
3. **Erase or keep.** On a new board, erase. On a light that is already set up, keep the data: its settings and Wi-Fi stay.
4. **A new board: press RESET** once the installation has finished. Only then it starts its firmware.
5. **Wi-Fi.** After the installation the dialog asks for your network (2.4 GHz) and its password.
6. **MQTT.** The sign stays blank and the lamps dark until the light knows your broker: its picture comes from the hub. Open *Logs & Console* in the dialog and tell the light where your broker is and which profile of the hub it shows:

   ```
   set mqtt_url mqtt://192.168.1.10:1883
   set mqtt_user doormutex-light
   set mqtt_pass ••••••••
   set profile office
   restart
   ```

   `show` prints the settings and what the light sees; `help` lists every command. The light then appears in Home Assistant by itself.

## Later updates

A light that is set up fetches new firmware over Wi-Fi: press *Update firmware* on the light's device page in Home Assistant, or send `ota` to it. Details in the [firmware guide](https://github.com/padalton/doormutex/blob/main/firmware/README.md#updates-over-the-air).

## What happens with your data

Everything runs in your browser. The page loads the firmware from doormutex.org and writes it over the cable; your Wi-Fi password goes over the same cable to the light and nowhere else. Nothing is sent to this site or to anyone.

The installer is [ESP Web Tools](https://github.com/esphome/esp-web-tools) {{< ewt-version >}} ([its licences](/vendor/esp-web-tools/{{< ewt-version >}}/LICENSES.txt)), served from this site like everything else here. This page and its German twin are the only ones on doormutex.org that run JavaScript, apart from the [Google sign-in relay](https://github.com/padalton/doormutex-site#google-sign-in-relay).
