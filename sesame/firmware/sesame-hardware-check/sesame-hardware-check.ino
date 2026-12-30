#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
Adafruit_SSD1306 oled(128, 64, &Wire, -1);
void setup() {
  Serial.begin(115200);
  unsigned long started = millis();
  while (!Serial && millis() - started < 4000) delay(10);
  Serial.println("Sesame S2 Mini hardware check - servo GPIOs are NOT driven.");
  Wire.begin(33, 35);
  uint8_t displayAddress = 0;
  for (uint8_t addr = 1; addr < 127; addr++) {
    Wire.beginTransmission(addr);
    if (Wire.endTransmission() == 0) {
      Serial.printf("I2C device at 0x%02X\n", addr);
      if (addr == 0x3C || addr == 0x3D) displayAddress = addr;
    }
  }
  if (!displayAddress) { Serial.println("No OLED detected: check 3.3V, GND, SDA=33, SCL=35."); return; }
  if (!oled.begin(SSD1306_SWITCHCAPVCC, displayAddress)) { Serial.println("OLED allocation failed."); return; }
  oled.clearDisplay(); oled.setTextColor(SSD1306_WHITE); oled.setTextSize(1);
  oled.setCursor(0,0); oled.println("SESAME / S2 MINI"); oled.println("OLED wiring detected");
  oled.printf("Address: 0x%02X\n", displayAddress); oled.println("SDA 33 / SCL 35");
  oled.println("Servos NOT driven"); oled.println("Next: motor tester"); oled.display();
  Serial.println("Check screen visually: I2C ACK alone does not identify SSD1306 vs SH1106.");
  if (displayAddress != 0x3C) Serial.println("Set main firmware OLED_I2C_ADDR to 0x3D and rebuild before main upload.");
}
void loop() { delay(1000); }
