# Sesame Crab Robot

An expressive 3D-printed quadruped with an ESP32-S2, eight servos and an OLED face.

<img src="HIVOTICS%20Seasme%20Crab%20Robot%20Poster.png" alt="Sesame Crab poster" width="360">

Zain Rashid's build of [Sesame Robot](https://github.com/dorianborian/sesame-robot), created by Dorian Todd.

It walks, turns, waves, dances and displays animated faces. Control it through the Wi-Fi web interface, JSON API or USB serial. See the [report](Sesame_Robot_Project_Report.pdf) for wiring, calibration, flashing and troubleshooting.

## Gallery

<img src="seasme%20looking.jpeg" alt="Sesame looking" width="360"> <img src="simulation.png" alt="Simulation" width="360">

[Pet companion](Seasme-pet%20companion.jpeg) | [Layout](layout.png) | [Wiring diagram](wiring%20diagram.png) | [Prototype](wiring%20mess.jpeg)

Watch: [Crab wave](crab%20wave.mp4) | [Robot demo](crab%20robot%20seasme%20by%20zain.mp4)

## Build and use

Use Arduino IDE 2.x with the ESP32 core, ESP32Servo, Adafruit SSD1306 and GFX libraries. See the [firmware guide](firmware/README.md).

The API has no authentication or HTTPS; keep it on a trusted local network. Upstream is licensed under [Apache-2.0](LICENSE).

## Project files
[Firmware](firmware/) | [CAD and hardware](hardware/) | [Motor testing](motor-testing/) | [Software](software/) | [Build workspace](sesame/)