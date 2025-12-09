#  LINX VI Reference 
The LINX VIs provide a hardware agnostic LabVIEW API for common peripherals and device functions.  See [LINX Internals](linx-internals) for an overview of the LINX architecture.

## Functions

  * [open-serial](open-serial)
  * [open-tcp](open-tcp)
  * [open-local](open-local)
  * [close](close)

 
## Peripherals

**Analog**
  * [analog-read-1-chan](analog-read-1-chan)
  * [analog-read-n-chans](analog-read-n-chans)
  * [analog-set-reference-voltage](analog-set-reference-voltage)
  * [analog-write-1-chan](analog-write-1-chan)
  * [analog-write-n-chans](analog-write-n-chans)

**Digital**
  * [digital-read-1-chan](digital-read-1-chan)
  * [digital-read-n-chans](digital-read-n-chans)
  * [digital-read-pulse-width](digital-read-pulse-width)
  * [digital-write-1-chan](digital-write-1-chan)
  * [digital-write-n-chans](digital-write-n-chans)
  * [digital-write-square-wave](digital-write-square-wave)
  * [digital-close](digital-close)

**PWM**
  * [pwm-set-duty-cycle-1-chan](pwm-set-duty-cycle-1-chan)
  * [pwm-set-duty-cycle-n-chans](pwm-set-duty-cycle-n-chans)

**I2C**
  * [i2c-open](i2c-open)
  * [i2c-read](i2c-read)
  * [i2c-write](i2c-write)
  * [i2c-close](i2c-close)

**SPI**
  * [spi-open](spi-open)
  * [spi-configure](spi-configure)
  * [spi-write-read-1-frame](spi-write-read-1-frame)
  * [spi-write-read-n-frames](spi-write-read-n-frames)

**UART**
  * [uart-open](uart-open)
  * [uart-set-baud-rate](uart-set-baud-rate)
  * [uart-get-bytes-available](uart-get-bytes-available)
  * [uart-read-byte-array](uart-read-byte-array)
  * [uart-read-string](uart-read-string)
  * [uart-write-byte-array](uart-write-byte-array)
  * [uart-write-string](uart-write-string)
  * [uart-close](uart-close)

## Sensors

**Accelerometers**
  * ADXL345 
 [Open](adxl345-open) 
 [Read](adxl345-read) 
 [Close](adxl345-close)
  * MMS8451 
  [Open](mma8451-open) 
 [Read](mma8451-read) 
 [Close](mma8451-close)
  * MMS8452 
  [Open](mma8452-open) 
 [Read](mma8452-read) 
 [Close](mma8452-close)
  * MPU60X0 
 [Open](mpu60x0-open) 
 [Read](mpu60x0-read) 
 [Close](mpu60x0-close)

**Lights**
  * BlinkM 
 [Open](blinkm-open) 
 [Go To RGB Color Now](blinkm-go-to-rgb-color-now)
  * WS2812 / NeoPixel 
 [Open](ws2812-open) 
 [Write One LED](ws2812-write-one-led) 
 [Write N LEDs](ws2812-write-n-leds) 
 [Refresh](ws2812-refresh) 
 [Close](ws2812-close)

**Display**
  * [seven-segment-display](seven-segment-display)
  * SSD1306 
 [Open](ssd1306-open) 
 [Enable Charge Pump](ssd1306-enable-charge-pump) 
 [Write Data](ssd1306-write-data) 
 [Set Display On/Off](ssd1306-set-display-on-off) 
 [Set Column Address Range](ssd1306-set-column-address-range) 
 [Set Page](ssd1306-set-page) 
 [Set Segment Remap](ssd1306-set-segment-remap)
 [Set COM Output Scan Direction](ssd1306-set-com-output-scan-direction)
 [Set COM Hardware Config](ssd1306-set-com-hw-config)

**Distance**
  * Ultrasonic 
 [GH-311](ultrasonic-gh-311) 
 [HC-SR04](ultrasonic-hc-sr04) 
 [PING)))](ultrasonic-ping)

**Mindstorms**
  * HiTechnic Accelerometer 
 [Open](accelerometer-open) 
 [Read](accelerometer-read) 
 [Close](accelerometer-close)

**Misc**
  * DS1307 
  [Open](ds1307-open) 
 [Read](ds1307-read) 
 [Write](ds1307-close)
  * [photocell](photocell)
  * [rgb-led](rgb-led)
  * [thumbstick](thumbstick)

**Motion**
  * Servo 
 [Open 1 Channel](servo-open-one-channel) 
 [Open N Channels](servo-open-n-channels) 
 [Set Pulse Width One Channel](servo-set-pulse-width-one-channel) 
 [Set Pulse Width N Channels](servo-set-pulse-width-n-channels) 
 [Close One Channel](servo-close-one-channel) 
 [Close N Channels](servo-close-n-channels)

**Pmods**
  * PmodACL 
 [Open](pmodacl-open) 
 [Read](pmodacl-read) 
 [Close](pmodacl-close)
  * PmodALS 
 [Open](pmodals-open) 
 [Read](pmodals-read)
  * PmodBT2 
 [Open](pmodbt2-open) 
 [Write/Read](pmodbt2-writeread) 
 [Close](pmodbt2-close) 
  * PmodCMPS 
 [Open](pmodcmps-open) 
 [Read](pmodcmps-read) 
 [Close](pmodcmps-close)
  * PmodGPS 
 [Open](pmodgps-open)
 [Read](pmodgps-read)
  * PmodGYRO 
 [Open](pmodgyro-open) 
 [Read](pmodgyro-read) 
 [Close](pmodgyro-close)
  * PmodJSTK 
 [Open](pmodjstk-open) 
 [Read](pmodjstk-read)
  * PmodMAXSONAR 
 [Open](pmodmaxsonar-open) 
 [Read](pmodmaxsonar-read) 
 [Close](pmodmaxsonar-close) 
  * PmodMIC3 
 [Open](pmodmic3-open) 
 [Read](pmodmic3-read)
  * PmodTC1 
 [Open](pmodtc1-open) 
 [Read](pmodtc1-read)
  * PmodTMP3 
 [Open](pmodtmp3-open) 
 [Read](pmodtmp3-read) 
 [Close](pmodtmp3-close) 
 
**Signal Generation**
  * AD9850 
 [Open](ad9850-open) 
 [Set Frequency and Phase](ad9850-set-frequency-and-phase)
  * LTC2631
 [Open](ltc2631-open) 
 [Write](ltc2631-write)

**Temperature**
  * TCN75a
 [Open](tcn75a-open) 
 [Read](tcn75a-read)
  * [thermistor](thermistor)
  * TMP3xPmodACL 
 [TMP35](tmp3x-tmp35) 
 [TMP36](tmp3x-tmp36) 
 [TMP37](tmp3x-tmp37)

## Utilities

  * [custom-command](custom-command)
  * [check-channel](check-channel)
  * [get-device-user-id](get-device-user-id)
  * [set-device-user-id](set-device-user-id)

## Devices

  * [LINX Supported Devices](supported_devices)
  * [Raspberry Pi 2](raspberry-pi-2-b-pinout)
  * [BeagleBone Black](beagle-bone-black-pinout)

## Protocol

  * [LINX Command Set](spec-start)
  * [Device Firmware Reference](firmware-start)

 
 
## Related Links


