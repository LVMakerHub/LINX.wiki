#  LINX VI Reference 
The LINX VIs provide a hardware agnostic LabVIEW API for common peripherals and device functions.  See [learn:libraries:linx:misc:linx-internals](learn:libraries:linx:misc:linx-internals) for an overview of the LINX architecture.

## Functions

  * [open-serial](open-serial.md)
  * [open-tcp](open-tcp.md)
  * [open-local](open-local.md)
  * [close](close.md)

 
## Peripherals

**Analog**
  * [analog-read-1-chan](analog-read-1-chan.md)
  * [analog-read-n-chans](analog-read-n-chans.md)
  * [analog-set-reference-voltage](analog-set-reference-voltage.md)
  * [analog-write-1-chan](analog-write-1-chan.md)
  * [analog-write-n-chans](analog-write-n-chans.md)

**Digital**
  * [digital-read-1-chan](digital-read-1-chan.md)
  * [digital-read-n-chans](digital-read-n-chans.md)
  * [digital-read-pulse-width](digital-read-pulse-width.md)
  * [digital-write-1-chan](digital-write-1-chan.md)
  * [digital-write-n-chans](digital-write-n-chans.md)
  * [digital-write-square-wave](digital-write-square-wave.md)
  * [digital-close](digital-close.md)

**PWM**
  * [pwm-set-duty-cycle-1-chan](pwm-set-duty-cycle-1-chan.md)
  * [pwm-set-duty-cycle-n-chans](pwm-set-duty-cycle-n-chans.md)

**I2C**
  * [i2c-open](i2c-open.md)
  * [i2c-read](i2c-read.md)
  * [i2c-write](i2c-write.md)
  * [i2c-close](i2c-close.md)

**SPI**
  * [spi-open](spi-open.md)
  * [spi-configure](spi-configure.md)
  * [spi-write-read-1-frame](spi-write-read-1-frame.md)
  * [spi-write-read-n-frames](spi-write-read-n-frames.md)

**UART**
  * [uart-open](uart-open.md)
  * [uart-set-baud-rate](uart-set-baud-rate.md)
  * [uart-get-bytes-available](uart-get-bytes-available.md)
  * [uart-read-byte-array](uart-read-byte-array.md)
  * [uart-read-string](uart-read-string.md)
  * [uart-write-byte-array](uart-write-byte-array.md)
  * [uart-write-string](uart-write-string.md)
  * [uart-close](uart-close.md)

## Sensors

**Accelerometers**
  * ADXL345 
 [Open](learn:libraries:linx:reference:labview:adxl345:open) 
 [Read](learn:libraries:linx:reference:labview:adxl345:read) 
 [Close](learn:libraries:linx:reference:labview:adxl345:close)
  * MMS8451 
  [Open](learn:libraries:linx:reference:labview:mma8451:open) 
 [Read](learn:libraries:linx:reference:labview:mma8451:read) 
 [Close](learn:libraries:linx:reference:labview:mma8451:close)
  * MMS8452 
  [Open](learn:libraries:linx:reference:labview:mma8452:open) 
 [Read](learn:libraries:linx:reference:labview:mma8452:read) 
 [Close](learn:libraries:linx:reference:labview:mma8452:close)
  * MPU60X0 
 [Open](learn:libraries:linx:reference:labview:mpu60x0:open) 
 [Read](learn:libraries:linx:reference:labview:mpu60x0:read) 
 [Close](learn:libraries:linx:reference:labview:mpu60x0:close)

**Lights**
  * BlinkM 
 [Open](learn:libraries:linx:reference:labview:blinkm:open) 
 [Go To RGB Color Now](learn:libraries:linx:reference:labview:blinkm:go-to-rgb-color-now)
  * WS2812 / NeoPixel 
 [Open]([learn:libraries:linx:reference:labview:ws2812:open) 
 [Write One LED](learn:libraries:linx:reference:labview:ws2812:write-one-led) 
 [Write N LEDs](learn:libraries:linx:reference:labview:ws2812:write-n-leds) 
 [Refresh](learn:libraries:linx:reference:labview:ws2812:refresh) 
 [Close](learn:libraries:linx:reference:labview:ws2812:close)

**Display**
  * [seven-segment-display](seven-segment-display.md)
  * SSD1306 
 [Open]([learn:libraries:linx:reference:labview:ssd1306:open) 
 [Enable Charge Pump]([learn:libraries:linx:reference:labview:ssd1306:enable-charge-pump) 
 [Write Data]([learn:libraries:linx:reference:labview:ssd1306:write-data) 
 [Set Display On/Off]([learn:libraries:linx:reference:labview:ssd1306:set-display-on-off) 
 [Set Column Address Range]([learn:libraries:linx:reference:labview:ssd1306:set-column-address-range) 
 [Set Page]([learn:libraries:linx:reference:labview:ssd1306:set-page) 
 [Set Segment Remap]([learn:libraries:linx:reference:labview:ssd1306:set-segment-remap)
 [Set COM Output Scan Direction]([learn:libraries:linx:reference:labview:ssd1306:set-com-output-scan-direction)
 [Set COM Hardware Config]([learn:libraries:linx:reference:labview:ssd1306:set-com-hw-config)

**Distance**
  * Ultrasonic 
 [GH-311]([learn:libraries:linx:reference:labview:ultrasonic:gh-311) 
 [HC-SR04]([learn:libraries:linx:reference:labview:ultrasonic:hc-sr04) 
 [PING)))]([learn:libraries:linx:reference:labview:ultrasonic:ping)

**Mindstorms**
  * HiTechnic Accelerometer 
 [Open]([learn:libraries:linx:reference:labview:hitechnic:accelerometer:open) 
 [Read]([learn:libraries:linx:reference:labview:hitechnic:accelerometer:read) 
 [Close]([learn:libraries:linx:reference:labview:hitechnic:accelerometer:close)

**Misc**
  * DS1307 
  [Open]([learn:libraries:linx:reference:labview:ds1307:open) 
 [Read]([learn:libraries:linx:reference:labview:ds1307:read) 
 [Write]([learn:libraries:linx:reference:labview:ds1307:close)
  * [photocell](photocell.md)
  * [rgb-led](rgb-led.md)
  * [thumbstick](thumbstick.md)

**Motion**
  * Servo 
 [Open 1 Channel](learn:libraries:linx:reference:labview:servo:servo-open-one-channel) 
 [Open N Channels]([learn:libraries:linx:reference:labview:servo:servo-open-n-channels) 
 [Set Pulse Width One Channel]([learn:libraries:linx:reference:labview:servo:servo-set-pulse-width-one-channel) 
 [Set Pulse Width N Channels]([learn:libraries:linx:reference:labview:servo:servo-set-pulse-width-n-channels) 
 [Close One Channel]([learn:libraries:linx:reference:labview:servo:servo-close-one-channel) 
 [Close N Channels]([learn:libraries:linx:reference:labview:servo:servo-close-n-channels)

**Pmods**
  * PmodACL 
 [Open](learn:libraries:linx:reference:labview:pmodacl:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodacl:read) 
 [Close]([learn:libraries:linx:reference:labview:pmodacl:close)
  * PmodALS 
 [Open](learn:libraries:linx:reference:labview:pmodals:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodals:read)
  * PmodBT2 
 [Open](learn:libraries:linx:reference:labview:pmodbt2:open) 
 [Write/Read]([learn:libraries:linx:reference:labview:pmodbt2:writeread) 
 [Close]([learn:libraries:linx:reference:labview:pmodbt2:close) 
  * PmodCMPS 
 [Open](learn:libraries:linx:reference:labview:pmodcmps:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodcmps:read) 
 [Close]([learn:libraries:linx:reference:labview:pmodcmps:close)
  * PmodGPS 
 [Open](learn:libraries:linx:reference:labview:pmodgps:open)
 [Read](learn:libraries:linx:reference:labview:pmodgps:read)
  * PmodGYRO 
 [Open](learn:libraries:linx:reference:labview:pmodgyro:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodgyro:read) 
 [Close]([learn:libraries:linx:reference:labview:pmodgyro:close)
  * PmodJSTK 
 [Open](learn:libraries:linx:reference:labview:pmodjstk:open) 
 [Read](learn:libraries:linx:reference:labview:pmodjstk:read)
  * PmodMAXSONAR 
 [Open](learn:libraries:linx:reference:labview:pmodmaxsonar:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodmaxsonar:read) 
 [Close]([learn:libraries:linx:reference:labview:pmodmaxsonar:close) 
  * PmodMIC3 
 [Open](learn:libraries:linx:reference:labview:pmodmic3:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodmic3:read)
  * PmodTC1 
 [Open](learn:libraries:linx:reference:labview:pmodtc1:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodtc1:read)
  * PmodTMP3 
 [Open](learn:libraries:linx:reference:labview:pmodtmp3:open) 
 [Read]([learn:libraries:linx:reference:labview:pmodtmp3:read) 
 [Close]([learn:libraries:linx:reference:labview:pmodtmp3:close) 
 
**Signal Generation**
  * AD9850 
 [Open](learn:libraries:linx:reference:labview:ad9850:open) 
 [Set Frequency and Phase]([learn:libraries:linx:reference:labview:ad9850:set-frequency-and-phase)
  * LTC2631
 [Open](learn:libraries:linx:reference:labview:ltc2631:open) 
 [Write]([learn:libraries:linx:reference:labview:ltc2631:write)

**Temperature**
  * TCN75a
 [Open](learn:libraries:linx:reference:labview:tcn75a:open) 
 [Read]([learn:libraries:linx:reference:labview:tcn75a:read)
  * [thermistor](thermistor.md)
  * TMP3xPmodACL 
 [TMP35](learn:libraries:linx:reference:labview:tmp3x:tmp35) 
 [TMP36](learn:libraries:linx:reference:labview:tmp3x:tmp36) 
 [TMP37](learn:libraries:linx:reference:labview:tmp3x:tmp37)

## Utilities

  * [custom-command](custom-command.md)
  * [check-channel](check-channel.md)
  * [get-device-user-id](get-device-user-id.md)
  * [set-device-user-id](set-device-user-id.md)

## Devices

  * [LINX Supported Devices](learn:libraries:linx:supported_devices)
  * [Raspberry Pi 2](learn:libraries:linx:device:raspberry-pi-2-b)
  * [BeagleBone Black](learn:libraries:linx:device:beagle-bone-black)

## Protocol

  * [LINX Command Set](learn:libraries:linx:spec:start)
  * [Device Firmware Reference](learn:libraries:linx:reference:firmware:start)

 
 
## Related Links

{{page>templates:software:makerhub:linx:related_links#Content&noheader&nofooter}}

