# Sesame — aapka S2 Mini / veroboard build

Project folder: D:\Personal\sesame
Original source: https://github.com/dorianborian/sesame-robot
Pinned commit: f328ed35f5cbcbdd44a5e16e3ec679d2caa00d92

## 1. Aapke exact components aur assumptions

- ESP32-S2 Mini V1.0.0 WEMOS/LOLIN: supported board, native USB-C.
- 8 x MG90S: 180-degree positional type hona chahiye. Continuous-rotation/360-degree type original walking firmware ke liye suitable nahin.
- 0.96-inch OLED: aapne 4-pin I2C SSD1306 128x64 confirm kiya. Main firmware address 0x3C hai. Check sketch 0x3D bhi detect karta hai.
- LM2596 HW411 adjustable buck: battery se regulated 5.0V rail.
- ON/OFF rocker switch: battery positive lead mein; koi GPIO connection nahin.
- 2S 18650 Li-ion pack: listing 7.4V nominal, 1000mAh. Full-charge voltage 8.4V. Capacity, discharge-current rating aur BMS protection alag specifications hain; supplied listing BMS/current rating confirm nahin karti.
- 3D printed parts ready: original mechanical orientation, horn fitting aur motor-location diagram follow karein. 18650 pack original recommended 14500 pack se bada ho sakta hai; frame fit physically check karein, pack ko squeeze/puncture na karein.

## 2. Hardware banate waqt pehle yeh karein

Battery disconnect rakhein. LM2596 ke OUT par kuch connect kiye baghair battery/switch se IN power dein. Multimeter DC voltage se OUT+ to OUT- naap kar trimmer se 5.0V set karein. Phir power disconnect karein aur baqi wiring karein. Trimmer ki direction module par depend karti hai; voltage dekh kar adjust karein.

Battery ko direct ESP32 VBUS, 3V3, OLED ya servos par na lagayen. Buck ka 5V output ESP32 ke VBUS/5V pad par jata hai, 3V3 par nahin. ESP32 GPIOs 3.3V logic hain.

## 3. Power connections — exact net list

| From | To |
|---|---|
| Battery red (+), polarity meter se verify | Rocker switch terminal A |
| Rocker switch terminal B | LM2596 IN+ |
| Battery black (-) | LM2596 IN- |
| LM2596 OUT+ (measured 5.0V) | Veroboard servo +5V bus |
| LM2596 OUT- | Veroboard GND bus |
| +5V bus | All 8 MG90S red leads |
| GND bus | All 8 MG90S brown/black leads |
| +5V bus, removable jumper | S2 Mini VBUS/5V pad, battery-only operation |
| GND bus | S2 Mini GND |
| S2 Mini 3V3 | OLED VCC, for a 3.3V-compatible SSD1306 module |
| S2 Mini GND | OLED GND |
| S2 Mini GPIO33 | OLED SDA |
| S2 Mini GPIO35 | OLED SCL |

OLED ke pad LABELS follow karein, connector order assume na karein. Original reference picture OLED ko 5V dikhati hai; yahan 3V3 recommended hai taake module ke I2C pull-ups ESP32 pins ko 5V na dein. Agar aapke module ko 5V supply zaroori ho to pehle uska circuit/pull-ups verify karein aur zaroorat par I2C level shifting karein.

Agar rocker switch 2-terminal hai to uske dono terminals positive lead mein series mein hain. Agar 3-terminal/illuminated hai, disconnected state mein multimeter continuity se actual switched pair identify karein; lamp terminal ko guess na karein. Switch ki DC current rating expected supply current ke liye sufficient honi chahiye.

## 4. Eight servo signal connections — original firmware order

| Header label | Motor tester ID | Servo name | Signal GPIO | Stand angle |
|---|---|---|---|---|
| H0 | 0 | R1 hip | 1 | 135 |
| H1 | 1 | R2 hip | 2 | 45 |
| H2 | 2 | L1 hip | 4 | 45 |
| H3 | 3 | L2 hip | 6 | 135 |
| H4 | 4 | R4 leg | 8 | 0 |
| H5 | 5 | R3 leg | 10 | 180 |
| H6 | 6 | L3 leg | 13 | 0 |
| H7 | 7 | L4 leg | 14 | 180 |

Har servo ka orange/yellow/white signal lead uski signal GPIO par. Red = +5V, brown/black = GND (apne servo markings verify karein). GPIO numbering chip GPIO hai; physical header pin count nahin. S2 Mini ke inner aur outer rows ke silk labels dhyan se dekhein.

Original physical motor map: upstream/docs/build-guide/assets/sesame-angle-guide.png. R1 hip ke saath R3 leg, R2 ke saath R4, L1 ke saath L3, L2 ke saath L4. Apni position diagram ke labels se match karein; servoPins array ko sorted physical order assume na karein.

## 5. Veroboard / perfboard banana

8 groups of 3 male header pins lagayen. Har group par GND, +5V, SIGNAL clearly label karein. Sab GND pins ko common bus, sab +5V pins ko doosri bus. Har SIGNAL pin independent rahe aur sirf uski assigned GPIO par jaye. Signal pins ko ek saath solder bridge na karein.

Perfboard ke isolated pads aur stripboard/veroboard ke continuous copper strips alag hain. Agar copper strips continuous hain to SIGNAL lanes aur crossing nets par required track cuts banayen. Power OFF par continuity test karein: GND-to-GND connected, +5V-to-+5V connected, +5V-to-GND short nahin, aur har signal doosre signal/bus se isolated. Board orientation badalne par pin order mirror ho sakta hai; servo plug ko labels dekh kar lagayen.

Short power/ground runs ke liye original guide 22AWG aur dense signal wiring ke liye 30AWG silicone wire recommend karti hai. Power current ko ESP32 ke header/PCB ke through daisy-chain na karein: buck se servo buses ko direct feed aur ESP32 ko separate branch dein. Heat-shrink, insulated joints aur strain relief lagayen.

## 6. Additional items / devices jo chahiye

- Small perfboard/veroboard, 8 x 3-pin male headers, S2 Mini headers/sockets if needed.
- 22AWG power wire, 30AWG signal wire, solder, flux, heat-shrink, zip ties.
- Multimeter aur USB-C DATA cable (charge-only cable se upload nahin hota).
- Battery ke existing connector ka matching pigtail; connector ka name/polarity photo se assume na karein.
- Removable +5V jumper to S2 VBUS; strongly useful for safe USB/bench work.
- Correct screws/servo horns: original BOM roughly 40 M2 x 5mm self-tapping screws aur 10 M2.5 x 5mm horn screws list karta hai; apne printed holes/servo thread se fit verify karein.
- 2S Li-ion suitable 8.4V CC/CV charger, aur verified 2S protection/BMS with adequate current rating if pack has none. LM2596 charger nahin hai. TP4056 single-cell board 2S pack ke liye nahin.
- Recommended: 1000uF, 10V-or-higher electrolytic across servo +5V/GND near headers (polarity correct), plus 100nF local bypass. Capacitor insufficient supply current ko fix nahin karta.
- Power system load test fail ho to adequately rated 5V regulator/supply upgrade. LM2596 IC is 3A class, lekin HW411 module ka actual continuous current thermal design, inductor aur component quality par depend karta hai. Eight simultaneous servo peaks isse exceed kar sakte hain. 1000mAh battery ka current delivery unknown hai.

## 7. Upload — no code editing required for confirmed hardware

Compiled artifacts har sketch ke liye artifacts/ mein hain. Teeno sketches compile aur binary checks PASS hain. Hardware ko yahan se physically flash nahin kiya gaya.

1. Battery switch OFF. Buck/servo +5V rail se ESP32 VBUS wire/jumper disconnect karein. Board ko USB se power dein; servos ki power disconnected rakhein.
2. 01_CHECK_OLED.cmd run karein. COM port list se S2 Mini ka port enter karein. 05_SERIAL_MONITOR.cmd open karein (115200). Display aur I2C address check karein. Yeh sketch servo pins drive nahin karta.
3. Agar port nahin milta: DATA cable use karein; onboard BOOT/0 hold, RESET press/release, BOOT release; COM list dobara dekhein. Native USB board hai, generic CP210x driver ko default solution assume na karein. Bootloader/runtime COM port alag ho sakta hai.
4. 02_TEST_MOTORS.cmd upload karein. Serial monitor open karein, tester Serial connection ka wait karta hai. Battery se servo bus power dein, lekin USB connected hone par buck +5V ko ESP32 VBUS se isolated rakhein. Common GND zaroor connected ho.
5. Horns/joints hata kar ek servo test karein: 0,90 then 0,80 then 0,100. stop PWM detach karta hai, electrical power disconnect nahin. Power OFF karke agla motor connect karein; IDs 0 through 7 repeat karein. Unusual buzzing, heating, binding ya rail sag par stop karein.
6. Original pulse range 732–2929us retained hai. Yeh wide range har MG90S variant ke liye guaranteed nahin. Unloaded travel verify kiye baghair extremes na command karein. Endpoint bind kare to main aur tester DONO mein min/max pulse range adjust karein, rebuild aur calibration dobara karein. Pinned ESP32Servo 3.0.9 library max pulse ko 2500us par clamp karti hai: requested 732–2929us ka effective range 732–2500us aur 90-degree command approximately 1616us hai. Yeh universal 1500us center nahin; tester aur main dono same library/mapping use karte hain.
7. Main robot software ke liye 03_UPLOAD_ROBOT.cmd run karein. Original main firmware servo channels attach karta hai; first boot par shafts/joints free rakhein.
8. Battery-only mode: USB unplug karein, power OFF par VBUS +5V jumper reconnect karein, phir switch ON. USB aur buck output ko same VBUS par parallel na karein.

## 8. Phone control aur mechanical calibration

WiFi: Sesame-Controller
Password: 12345678
Browser: http://192.168.4.1 (phone ka mobile data off karna helpful ho sakta hai; no-internet WiFi par stay connected select karein).

Main firmware serial commands SPACE-separated hain: 0 90 (motor 0 to 90), all 90, run rest, run stand. Motor tester commands COMMA-separated hain: 0,90 and all,90. In dono syntaxes ko mix na karein. Main web numeric motor IDs 1–8 hote hain; labels R1/R2/L1/L2/R4/R3/L3/L4 less confusing hain.

Original angle diagram dekh kar servo IDs check karein. Pehle unloaded servos, phir supported robot par Rest/Stand test karein. Rest = sab 90 degrees. Stand table above use hoti hai. Hips mirrored X stance banate hain. Original assembly guide mein Stand holding position par joints fit kiye jate hain; original reference photo aur angle diagram follow karein, binding check karke final horn screws tighten karein. Software missing mechanical calibration ko automatically correct nahin kar sakta.

Fine trim: main serial command subtrim 0 2 sets motor 0 offset +2 degrees. subtrim save sirf C++ initializer print karta hai; flash mein persist NAHIN karta. Printed initializer ko main source servoSubtrim array mein paste karke 04_BUILD_ALL.cmd run aur main re-upload karein.

## 9. Build aur files

04_BUILD_ALL.cmd teen sketches rebuild karta hai. 05_SERIAL_MONITOR.cmd serial monitor kholta hai. Upload se pehle open serial monitor close karein taake COM port free ho. 06_SETUP_FULL_TOOLCHAIN.cmd optional full all-target ESP32 reinstall/download hai; ready binaries upload karne ke liye isko run karna zaroori nahin.

Versions: Arduino CLI 1.3.1; Espressif Arduino core 3.0.7; ESP32Servo 3.0.9; SSD1306 2.5.13; GFX 1.11.11; BusIO 1.17.0. Local S2-only toolchain stores required board/compiler/SDK files. USB CDC enabled; upload 115200 baud; other board defaults used. Original author pins servo library 3.0.9 because later releases have a reported multiple-channel issue.

Firmware: firmware/sesame-firmware-main/sesame-firmware-main.ino. Original code preserved in upstream/. Added scripts are in scripts/. VERSIONS.json and UPSTREAM_COMMIT.txt identify source. BUILD-STATUS.txt contains verification status. Full project is local; no account, cloud service or home WiFi credentials required for AP control.

## 10. Troubleshooting and what remains physical

Brownout/reboot under motion: measure +5V at servo bus and ESP32 during load, inspect wiring/grounds, battery capability and buck heat. Increasing motorCurrentDelay in web Settings may reduce transition bursts but does not eliminate servo holding current or compensate for an inadequate supply. Stop at binding or excessive temperature.

Wrong leg moves: header ID/name mapping check karein. Correct leg wrong direction: horn orientation and original angle diagram verify karein before changing firmware. Blank OLED: hardware-check address, power and SDA/SCL labels verify; if 0x3D, edit OLED_I2C_ADDR in main then rebuild; SH1106 needs a different display driver, not just address change.

No battery-voltage monitoring is present: listed components mein divider/ADC battery monitor nahin hai. Firmware battery level ya low-voltage cutoff provide nahin karta. Charger/BMS/cell limits and pack-current rating verify karna baqi hai. Use se pehle power capacity, servo travel and mechanical clearance bench-test karein. Compilation software correctness ka build check hai; physical walking performance ka test nahin.

## Sources

- Original build, firmware and wiring: https://github.com/dorianborian/sesame-robot/tree/f328ed35f5cbcbdd44a5e16e3ec679d2caa00d92
- WEMOS S2 Mini: https://www.wemos.cc/en/latest/s2/s2_mini.html
- WEMOS V1.0.0 schematic: https://www.wemos.cc/en/latest/_static/files/sch_s2_mini_v1.0.0.pdf
- TI LM2596: https://www.ti.com/product/LM2596
- TowerPro MG90S: https://towerpro.com.tw/product/mg90s-3/

Updated native-USB uploader: automatic Espressif port selection; 115200 baud; no_reset_stub; all four read-back MD5 checks required. Check upload-last.log and UPLOAD-STATUS.json. Release BOOT and press RESET after successful flash.
