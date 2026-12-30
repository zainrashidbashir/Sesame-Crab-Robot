# Sesame Crab Robot

An expressive 3D-printed quadruped with an ESP32-S2, eight servos and an OLED face.

<img src="HIVOTICS%20Seasme%20Crab%20Robot%20Poster.png" alt="Sesame Crab poster" width="360">

Zain Rashid's build of [Sesame Robot](https://github.com/dorianborian/sesame-robot), created by Dorian Todd.

It walks, turns, waves, dances and displays animated faces. Control it through the Wi-Fi web interface, JSON API or USB serial. See the [report](Sesame_Robot_Project_Report.pdf) for wiring, calibration, flashing and troubleshooting.

## Gallery

<img src="seasme%20looking.jpeg" alt="Sesame looking" width="360"> <img src="simulation.png" alt="Simulation" width="360">

[Pet companion](Seasme-pet%20companion.jpeg) | [Layout](layout.png) | [Wiring diagram](wiring%20diagram.png) | [Prototype](wiring%20mess.jpeg)

Watch: [Crab wave](crab%20wave.mp4) | [Robot demo](crab%20robot%20seasme%20by%20zain.mp4)

### 3D printing

<img src="3d-printing/printer.jpeg" alt="3D printer" width="360">

## Build and use

Use Arduino IDE 2.x with the ESP32 core, ESP32Servo, Adafruit SSD1306 and GFX libraries. See the [firmware guide](firmware/README.md).

The API has no authentication or HTTPS; keep it on a trusted local network. Upstream is licensed under [Apache-2.0](LICENSE).

## Project files
[Firmware](firmware/) | [CAD and hardware](hardware/) | [Motor testing](motor-testing/) | [Software](software/) | [Build workspace](sesame/)

## Hardware and calibration

This build uses a LOLIN S2 Mini (ESP32-S2), eight servos, a 128×64 SSD1306 OLED and a 3D-printed four-legged chassis. Start with the [wiring diagram](wiring%20diagram.png), [servo layout](layout.png) and [CAD files](hardware/cad/).

Use a regulated 5 V supply capable of 3 A for the servos, with a common ground to the controller. Check the wiring and calibrate the joints before running movements; the [project report](Sesame_Robot_Project_Report.pdf) covers assembly, calibration and troubleshooting.

## Quick start: LOLIN S2 Mini

**1. Prepare the tools.** Install Arduino IDE 2.x, the ESP32 board core, ESP32Servo 3.0.9, Adafruit SSD1306 and Adafruit GFX. The [firmware guide](firmware/README.md) recommends ESP32Servo 3.0.9 because newer versions can affect multiple servo channels.

**2. Open and flash.** Open [sesame-firmware-main.ino](firmware/sesame-firmware-main.ino) in Arduino IDE, keeping its header files in the sketch folder. Select LOLIN S2 Mini and the correct USB port. The guide specifies USB CDC on Boot enabled, the Default 4MB with SPIFFS partition scheme and an upload speed of 921600. Verify and upload the sketch.

**3. Connect and explore.** Connect to the robot's access point and use its web interface, or explore the JSON API and USB serial CLI. The [firmware guide](firmware/README.md) documents network configuration, endpoints and examples. Keep the unauthenticated, unencrypted API on a trusted local network.

**4. Test carefully.** Calibrate the servos and try short movements with room around the robot. If a servo or display behaves unexpectedly, recheck power, wiring and the report's troubleshooting section.