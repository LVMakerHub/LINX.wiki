#  LINX Specification 
The LabVIEW Interface for X (LINX) is intended to replace the LabVIEW Interfaces for Arduino and Chipkit and provide a generic protocol for LabVIEW to interface with any programmable device, but specifically targeted at microcontrollers and SoCs.

# = Overview =
LINX will provide a high level G API that allows users to communicate with LINX enabled devices.  A firmware spec will be provided for developers to create LINX firmware for their target of choice.

#  Features 
  * Standard commands for hardware agnostic actions
  * Hardware specific commands for advanced functionality
  * Variable length packets with error checking
  * TCP and Serial communication
  * Firmware version checking 


[Packet Overview](spec-packet-overview) 

[Return Status](fw-status)

##  Devices 
[Supported Devices](linx_supported_devices) 


## Error Codes
[Error Codes](spec-error-codes)

##  Flash Memory Config Data 
[Flash Memory Config Data](spec-flash-memory-config-data) 



#  Commands 

  |    Command    |   Function   |   Status   |
  |   ---   |  ---  |   ---   | 
  |     System Commands   (0x0000 - 0x003F)    |  |    |
  |   0x0000   |  [System Sync](spec-system-sync)  |   Required   | 
  |   0x0001   |  [System Flush](spec-system-flush) |   Recommended   |
  |   0x0002   |  [System Reset](spec-system-reset) |   Recommended   |
  |   0x0003   |  [Get Device ID](spec-get-device-id) |   Required   | 
  |   0x0004   |  [Get Firmware Version](spec-get-firmware-version) |   Required   |
  |   0x0005   |  [System Get Max Baud Rate](spec-system-get-max-baud-rate) |   Required (For Serial Interface)   |
  |   0x0006   |  [System Set Baud Rate](spec-system-set-baud-rate) |   Required (For Serial Interface)   |  
  |   0x0007   |  [System Get Max Packet Size](spec-system-get-max-packet-size) |   Optional   |
  |   0x0008   |  [Get DIO Pins](spec-get-dio-pins) |  Recommended  |
  |   0x0009   |  [Get AI Pins](spec-get-ai-pins) |   Recommended  |
  |   0x000A   |  [Get AO Pins](spec-get-ao-pins) |   Recommended  |
  |   0x000B   |  [Get PWM Pins](spec-get-pwm-pins) |   Recommended  |
  |   0x000C   |  [Get QE Pins](spec-get-qe-pins) |   Recommended  |
  |   0x000D   |  [Get UART Channels](spec-get-uart-channels) |   Recommended  |
  |   0x000E   |  [Get I2C Channels](spec-get-i2c-channels) |   Recommended  |
  |   0x000F   |  [Get SPI Channels](spec-get-spi-channels) |   Recommended  |
  |   0x0010   |  [Get CAN Pins](spec-get-can-pins) |   Recommended  |
  |   0x0011   |  [Disconnect](spec-disconnect) |   Optional   |
  |   0x0012   |  [Set Device User ID](spec-set-device-user-id) |   Required   |
  |   0x0013   |  [Get Device User ID](spec-get-device-user-id) |   Required   |
  |   0x0014   |  [Set Device Ethernet IP](spec-set-device-ethernet-ip) |   Optional (Required For Ethernet Interface)   |
  |   0x0015   |  [Get Device Ethernet IP](spec-get-device-ethernet-ip) |   Optional (Required For Ethernet Interface)   |
  |   0x0016   |  [Set Device Ethernet Port](spec-set-device-ethernet-port) |  Optional (Required For Ethernet Interface)   |
  |   0x0017   |  [Get Device Ethernet Port](spec-get-device-ethernet-port) |  Optional (Required For Ethernet Interface)   |
  |   0x0018   |  [Set Device WIFI IP](spec-set-device-wifi-ip) |   Optional (Required For WIFI Interface)   |
  |   0x0019   |  [Get Device WIFI IP](spec-get-device-wifi-ip) |   Optional (Required For WIFI Interface)   |
  |   0x001A   |  [Set Device WIFI Port](spec-set-device-wifi-port) |   Optional (Required For WIFI Interface)   |
  |   0x001B   |  [Get Device WIFI Port](spec-get-device-wifi-port) |   Optional (Required For WIFI Interface)   |
  |   0x001C   |  [Set Device WIFI SSID](spec-set-device-wifi-ssid) |   Optional (Required For WIFI Interface)   |
  |   0x001D   |  [Get Device WIFI SSID](spec-get-device-wifi-ssid) |   Optional (Required For WIFI Interface)   |
  |   0x001E   |  [Set Device WIFI Security Type](spec-set-device-wifi-security-type) |   Optional (Required For WIFI Interface)   |
  |   0x001F   |  [Get Device WIFI Security Type](spec-get-device-wifi-security-type) |   Optional (Required For WIFI Interface)   |
  |   0x0020   |  [Set Device WIFI Security PW](spec-set-device-wifi-security-pw) |   Optional (Required For WIFI Interface)   |
  |   0x0021   |  [Get Device WIFI Security PW](spec-get-device-wifi-security-pw) |   Optional (Required For WIFI Interface)   |
  |   0x0022   |  [Set Device LINX Max Baud](spec-set-device-linx-max-baud) |   Optional   |
  |   0x0023   |  [Get Device LINX Max Baud](spec-get-device-linx-max-baud) |   Optional   |
  |   0x0024   |  [Get Device Name](spec-get-device-name) |   Required  |
  |   0x0025   |  [Get Device Servo Chans](spec-get-device-servo-chans) |   Required  |
  |  0x0025 - 0x003F   | Reserved |    |
  |  Digital I/O   (0x0040 - 0x005F)  |  |    |
  |   0x0040   | [Digital Set Pin Mode](spec-digital-set-pin-mode)  |   Optional   |
  |   0x0041   | [Digital Write](spec-digital-write) |   Recommended   | 
  |   0x0042   | [Digital Read](spec-digital-read) |   Recommended   | 
  |   0x0043   | [Digital Write Square Wave](spec-digital-write-square-wave) |   Recommended   | 
  |   0x0044   | [Digital Read Pulse Width](spec-digital-read-pulse-width) |   Recommended   | 
  |   0x0045 - 0x005F  | Reserved |    |
  |  Analog I/O   (0x0060- 0x007F)  |  |    |
  |   0x0060  | [Analog Set Ref](spec-analog-set-ref) |   Optional   | 
  |   0x0061  | [Analog Get Ref](spec-analog-get-ref) |   Optional   | 
  |   0x0062  | [Analog Set Resolution](spec-analog-set-resolution) |   Optional   | 
  |   0x0063  | [Analog Get Resolution](spec-analog-get-resolution) |   Optional   | 
  |   0x0064  | [Analog Read](spec-analog-read) |   Recommended   | 
  |   0x0065  | [Analog Write](spec-analog-write) |   Optional   | 
  |   0x0066- 0x007F  | Reserved |    |
  |  PWM   (0x0080 - 0x009F)  |  |    |
  |   0x0080  | [PWM Open](spec-pwm-open) |   Optional   |
  |   0x0081  | [PWM Set Mode](spec-pwm-set-mode) |   Optional   |
  |   0x0082  | [PWM Set Frequency](spec-pwm-set-frequency) |   Recommended   | 
  |   0x0083  | [PWM Set Duty Cylce](spec-pwm-set-duty-cylce) |   Recommended   | 
  |   0x0084  | [PWM Close](spec-pwm-close) |   Optional   |
  |   0x0085- 0x009F  | Reserved |     |
  |  Quadrature Encoder   (0x00A0- 0x00BF)  |  |    |
  |  0x00A0- 0x00BF  | Reserved |     |
  |  UART   (0x00C0- 0x00DF)  |  |    |
  |   0x00C0  | [UART Open](spec-uart-open) |   Recommended   |
  |   0x00C1  | [UART Set Baud Rate](spec-uart-set-baud-rate) |   Recommended   |
  |   0x00C2  | [UART Bytes Available](spec-uart-bytes-available) |   Recommended   |
  |   0x00C3  | [UART Read](spec-uart-read) |   Recommended   |
  |   0x00C4  | [UART Write](spec-uart-write) |   Recommended   |
  |   0x00C5   | [UART Close](spec-uart-close) |  Recommended   |
  |  0x00C6- 0x0DF  | Reserved |     |
  |  I2C   (0x00E0 - 0x00FF)  |  |    |
  |   0x00E0   | [I2C Open Master](spec-i2c-open-master) |   Recommended   |
  |   0x00E1   | [I2C Set Clock](spec-i2c-set-clock) |   Optional   | 
  |   0x00E2   | [I2C Write](spec-i2c-write) |   Recommended   |
  |   0x00E3   | [I2C Read](spec-i2c-read) |   Recommended   |
  |   0x00E4   | [I2C Close](spec-i2c-close) |   Recommended   |
  |  0x00E5 - 0x00FF  | Reserved |     |
  |  SPI   (0x0100- 0x011F)  |  |    |
  |   0x0100  | [SPI Open](spec-spi-open) |   Recommended   |
  |   0x0101  | [SPI Set Bit Order](spec-spi-set-bit-order) |   Recommended   |
  |   0x0102  | [SPI Set Clock Rate](spec-spi-set-clock-rate) |   Recommended   |
  |   0x0103  | [SPI Set Mode](spec-spi-set-mode) |   Recommended   |
  |   0x0104  | [SPI Set Frame Size](spec-spi-set-frame-size) |   Legacy   |
  |   0x0105  | [SPI Set CS Logic Level](spec-spi-set-cs-logic-level) |   Legacy   |
  |   0x0106  | [SPI Set CS Pin](spec-spi-set-cs-pin) |   Legacy   |
  |   0x0107  | [SPI Write Read](spec-spi-write-read) |   Recommended   |
  |   0x0108 - 0x011F   | Reserved |     |
  |  CAN   (0x0120 - 0x013F )  |  |    |
  |  0x0120- 0x013F   | Reserved |   Optional   |
  |  Servo (0x0140 - 0x015F)  |  |    |
  |   0x0140  | [Servo Init](spec-servo-init) |   Recommended   |
  |   0x0141  | [Servo Set Pulse Width](spec-servo-set-pulse-width) |   Recommended   |
  |   0x0142  | [Servo Close](spec-servo-close) |   Recommended   |
  |  WS2812(0x0160 - 0x0167)  |  |    |
  |   0x0160  | [WS2812 Open](spec-ws2812-open) |   Optional   |
  |   0x0161  | [WS2812 Write One Pixel](spec-ws2812-write-one-pixel) |   Optional   |
  |   0x0162  | [WS2812 Write N Pixels](spec-ws2812-write-n-pixels) |   Optional   |
  |   0x0163  | [WS2812 Refresh](spec-ws2812-refresh) |   Optional   |
  |   0x0164  | [WS2812 Close](spec-ws2812-close) |   Optional   |
  |  Reserved   (0x0140- 0xFBFF)  |  |    |
  |  320 - 64511  | Reserved |  N/A  |
  |  User Commands   (0xFC00- 0xFFFF)  |  |    |
  |  0xFC00- 0xFFFF  | These values are reserve for 
 custom user commands and will 
 never be used in official LINX 
 packets. |  N/A  |