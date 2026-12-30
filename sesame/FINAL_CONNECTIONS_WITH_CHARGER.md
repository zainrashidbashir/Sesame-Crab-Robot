# Sesame — final connection table with IP2326 charger

**CHARGER STATUS: HOLD — abhi battery se connect ya charge na karein.** Seller battery SKU B556/L50/Th25 page and Injoinic IP2326 datasheet checked: voltage class is compatible in 2S/8.4V configuration, but battery maximum charging current and internal BMS are undocumented. Two external battery leads do not expose a midpoint for external balancing. Actual supplied charger configuration has not been inspected. This is unverified compatibility, not proof that the charger is defective or inherently incompatible.

Robot wiring final. Charger branch CONDITIONAL: confirm actual board revision/pad functions, 2S/8.4V setting, battery protection and the battery manufacturer's allowable charge current before energizing it. Firmware and compiled binaries are unchanged.

## Power and charging

| From | To | Condition / note |
|---|---|---|
| Battery pack external positive / red | Rocker switch terminal A | Verify connector polarity with meter |
| Rocker switch terminal B | LM2596 IN+ | Use switched contact pair; no GPIO |
| Battery pack external negative / black | LM2596 IN- | Pack protection must be verified |
| LM2596 OUT+ | Veroboard +5V bus | Set and measure 5.0V before connecting electronics |
| LM2596 OUT- | Veroboard GND bus | Common ground |
| +5V bus | All eight servo RED wires | Direct power distribution, not through ESP32 |
| GND bus | All eight servo BROWN/BLACK wires | Verify servo lead colors |
| +5V bus via REMOVABLE jumper | S2 Mini VBUS/5V | Battery-only mode; disconnect this jumper before USB |
| GND bus | S2 Mini GND | Keep common during serial motor tests |
| S2 Mini 3V3 | OLED VCC | Confirmed 3.3V-compatible SSD1306 module |
| S2 Mini GND | OLED GND | Follow labels, not connector order |
| S2 Mini GPIO33 | OLED SDA | Signal |
| S2 Mini GPIO35 | OLED SCL | Signal |
| External 5V USB adapter | IP2326 Type-C INPUT | Separate charger input; never connect battery to VCC input |
| IP2326 B+ | Protected pack external +, before robot switch | CONDITIONAL charging branch; not the 5V servo bus |
| IP2326 B- | Protected pack external - | If adding a BMS, follow its charge port wiring; don't bypass protection |
| IP2326 D / G / NTC / other config pads | No guessed connection | Actual board pad functions and balance wiring still need confirmation |

Switch OFF while charging. Charging branch connects before the robot switch, so the battery can charge with the robot OFF. Unplug the charger before running the robot. Do not power the robot through the charger input or assume it provides load sharing.

## Eight servo signals

| Header | Tester ID | Servo | S2 Mini GPIO |
|---|---|---|---|
| H0 | 0 | R1 hip | 1 |
| H1 | 1 | R2 hip | 2 |
| H2 | 2 | L1 hip | 4 |
| H3 | 3 | L2 hip | 6 |
| H4 | 4 | R4 leg | 8 |
| H5 | 5 | R3 leg | 10 |
| H6 | 6 | L3 leg | 13 |
| H7 | 7 | L4 leg | 14 |

Each servo orange/yellow/white wire goes only to its assigned signal GPIO. On veroboard, +5V pins share one bus, GND pins share another bus, and all eight signal pins remain separate. Cut continuous copper strips as necessary. Verify no shorts with power disconnected.

## Charger checks still required

- Battery is 2S: use 8.4V charge termination, NEVER 12.6V/3S. Exact jumper/resistor changes depend on the actual PCB revision; do not copy settings from a different IP2326 board.
- The product page contains conflicting model/current descriptions (V1342/IP2326, LX LISC V2.2 and up to 2A). Use the actual PCB markings and schematic to confirm settings.
- 1.5A is the charger's capability, not proof that this unmarked 1000mAh pack accepts it. 1.5A on 1000mAh is 1.5C. Obtain the pack charge-current rating and configure the charger at or below it; do not assume 1.5A is safe.
- IP2326 supports 2S balancing through a midpoint sense connection. A pack exposing only positive/negative cannot provide that midpoint. A two-wire connection does NOT balance the cells.
- Do not connect a balance pad to ground or full pack positive as a substitute for the midpoint. Do not cut the pack wrap or solder directly to cells to obtain it. Use a properly assembled protected pack with a documented balance lead, or have the supplier provide it.
- A charging IC's charging protections do not establish that the battery has discharge undervoltage/overcurrent protection. Verify a suitable 2S BMS/protected pack separately; the listing does not establish this.
- Send clear photos of the actual charger FRONT and BACK, including all labels/jumpers, for an exact pad-level charging map. Until then, leave the charging branch unpowered.

## USB flashing / testing

Battery OFF and disconnect the +5V-to-VBUS jumper before plugging S2 Mini USB in. For battery-powered servo testing with USB serial, board gets USB power, servo bus gets buck power, +5V-to-VBUS remains disconnected and GND stays common. First test horns/joints removed.

## Sources

Seller listing and board reference photo:
https://digilog.pk/products/type-c-usb-2-3s-bms-15w-8-4v-12-6v-1-5a-lithium-battery-charging-boost-module-with-balanced-support-fast-charge-with-indicator

Manufacturer IP2326 datasheet (Injoinic, hosted by M5Stack), pins and charging/balance functions:
https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1132/IP2326.pdf

Robot source pin mapping:
https://github.com/dorianborian/sesame-robot/blob/f328ed35f5cbcbdd44a5e16e3ec679d2caa00d92/firmware/sesame-firmware-main.ino

Battery listing checked: https://digilog.pk/products/rechargeable-2000mah-7-4v-li-ion-battery-pack-in-pakistan
