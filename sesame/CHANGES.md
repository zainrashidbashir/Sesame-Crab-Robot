# Local integration

Original repository: https://github.com/dorianborian/sesame-robot
Commit: f328ed35f5cbcbdd44a5e16e3ec679d2caa00d92

- Full original repository preserved in upstream/, with Apache-2.0 license.
- Main firmware and motor tester placed into Arduino-compatible sketch folders.
- Original S2 Mini pins, faces, movement sequences, servo pulse mapping and WiFi defaults preserved.
- Added hardware-check sketch: scans I2C GPIO33/35 and displays a test page without driving servos.
- Added local pinned Windows build/upload tools, binaries and Roman Urdu wiring/bring-up guide.
- Upload speed 115200 for reliability; USB CDC enabled. S2 Mini board defaults otherwise apply.
- Wiring recommendation: OLED VCC on 3V3 (for a 3.3V-compatible SSD1306 module) to keep I2C pull-ups at ESP32 logic voltage; the reference picture shows OLED VCC on 5V.
- Hardware operation has not been tested; servo travel and power capacity need bench verification.

- Upload fix: use bundled official esptool 4.6 with --after no_reset_stub and original four flash offsets; explicitly request manual RESET after flashing. Core 3.0.7 hard-codes hard_reset and reports exit 1 when an S2 entered download mode through GPIO0. Binaries unchanged.

- Native USB upload: auto-select the current Espressif port, keep the flasher stub running instead of resetting it back to ROM, and require all four built-in read-back MD5 checks plus zero exit status. Save upload-last.log and UPLOAD-STATUS.json. Manual RESET still required to run the app.
