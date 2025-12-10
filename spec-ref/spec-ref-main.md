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


[learn:libraries:linx:spec:packet_overview](learn:libraries:linx:spec:packet_overview) 

[learn:libraries:linx:spec:return_status](learn:libraries:linx:spec:return_status)

##  Devices 
[[[learn:libraries:linx:devices]([[learn:libraries:linx:devices) 


## Error Codes
[learn:libraries:linx:spec:error_codes](learn:libraries:linx:spec:error_codes)

##  Flash Memory Config Data 
[[[learn:libraries:linx:flash_memory_config_data]([[learn:libraries:linx:flash_memory_config_data) 



#  Commands 

  |    Command    |   Function   |   Status   |
  |   ---   |  ---  |   ---   | 
  |     System Commands   (0x0000 - 0x003F)    |  |    |
  |   0x0000   |  [learn:libraries:linx:spec:system_sync](learn:libraries:linx:spec:system_sync)  |   Required   | 
  |   0x0001   |  [learn:libraries:linx:spec:system_flush](learn:libraries:linx:spec:system_flush) |   Recommended   |
  |   0x0002   |  [learn:libraries:linx:spec:system_reset](learn:libraries:linx:spec:system_reset) |   Recommended   |
  |   0x0003   |  [learn:libraries:linx:spec:get_device_id](learn:libraries:linx:spec:get_device_id) |   Required   | 
  |   0x0004   |  [learn:libraries:linx:spec:get_firmware_version](learn:libraries:linx:spec:get_firmware_version) |   Required   |
  |   0x0005   |  [learn:libraries:linx:spec:system_get_max_baud_rate](learn:libraries:linx:spec:system_get_max_baud_rate) |   Required (For Serial Interface)   |
  |   0x0006   |  [learn:libraries:linx:spec:system_set_baud_rate](learn:libraries:linx:spec:system_set_baud_rate) |   Required (For Serial Interface)   |  
  |   0x0007   |  [learn:libraries:linx:spec:system_get_max_packet_size](learn:libraries:linx:spec:system_get_max_packet_size) |   Optional   |
  |   0x0008   |  [learn:libraries:linx:spec:get_dio_pins](learn:libraries:linx:spec:get_dio_pins) |  Recommended  |
  |   0x0009   |  [learn:libraries:linx:spec:get_ai_pins](learn:libraries:linx:spec:get_ai_pins) |   Recommended  |
  |   0x000A   |  [learn:libraries:linx:spec:get_ao_pins](learn:libraries:linx:spec:get_ao_pins) |   Recommended  |
  |   0x000B   |  [learn:libraries:linx:spec:get_pwm_pins](learn:libraries:linx:spec:get_pwm_pins) |   Recommended  |
  |   0x000C   |  [learn:libraries:linx:spec:get_qe_pins](learn:libraries:linx:spec:get_qe_pins) |   Recommended  |
  |   0x000D   |  [learn:libraries:linx:spec:get_uart_channels](learn:libraries:linx:spec:get_uart_channels) |   Recommended  |
  |   0x000E   |  [learn:libraries:linx:spec:get_i2c_channels](learn:libraries:linx:spec:get_i2c_channels) |   Recommended  |
  |   0x000F   |  [learn:libraries:linx:spec:get_spi_channels](learn:libraries:linx:spec:get_spi_channels) |   Recommended  |
  |   0x0010   |  [learn:libraries:linx:spec:get_can_pins](learn:libraries:linx:spec:get_can_pins) |   Recommended  |
  |   0x0011   |  [learn:libraries:linx:spec:disconnect](learn:libraries:linx:spec:disconnect) |   Optional   |
  |   0x0012   |  [learn:libraries:linx:spec:set_device_user_id](learn:libraries:linx:spec:set_device_user_id) |   Required   |
  |   0x0013   |  [learn:libraries:linx:spec:get_device_user_id](learn:libraries:linx:spec:get_device_user_id) |   Required   |
  |   0x0014   |  [learn:libraries:linx:spec:set_device_ethernet_ip](learn:libraries:linx:spec:set_device_ethernet_ip) |   Optional (Required For Ethernet Interface)   |
  |   0x0015   |  [learn:libraries:linx:spec:get_device_ethernet_ip](learn:libraries:linx:spec:get_device_ethernet_ip) |   Optional (Required For Ethernet Interface)   |
  |   0x0016   |  [learn:libraries:linx:spec:set_device_ethernet_port](learn:libraries:linx:spec:set_device_ethernet_port) |  Optional (Required For Ethernet Interface)   |
  |   0x0017   |  [learn:libraries:linx:spec:get_device_ethernet_port](learn:libraries:linx:spec:get_device_ethernet_port) |  Optional (Required For Ethernet Interface)   |
  |   0x0018   |  [learn:libraries:linx:spec:set_device_wifi_ip](learn:libraries:linx:spec:set_device_wifi_ip) |   Optional (Required For WIFI Interface)   |
  |   0x0019   |  [learn:libraries:linx:spec:get_device_wifi_ip](learn:libraries:linx:spec:get_device_wifi_ip) |   Optional (Required For WIFI Interface)   |
  |   0x001A   |  [learn:libraries:linx:spec:set_device_wifi_port](learn:libraries:linx:spec:set_device_wifi_port) |   Optional (Required For WIFI Interface)   |
  |   0x001B   |  [learn:libraries:linx:spec:get_device_wifi_port](learn:libraries:linx:spec:get_device_wifi_port) |   Optional (Required For WIFI Interface)   |
  |   0x001C   |  [learn:libraries:linx:spec:set_device_wifi_ssid](learn:libraries:linx:spec:set_device_wifi_ssid) |   Optional (Required For WIFI Interface)   |
  |   0x001D   |  [learn:libraries:linx:spec:get_device_wifi_ssid](learn:libraries:linx:spec:get_device_wifi_ssid) |   Optional (Required For WIFI Interface)   |
  |   0x001E   |  [learn:libraries:linx:spec:set_device_wifi_security_type](learn:libraries:linx:spec:set_device_wifi_security_type) |   Optional (Required For WIFI Interface)   |
  |   0x001F   |  [learn:libraries:linx:spec:get_device_wifi_security_type](learn:libraries:linx:spec:get_device_wifi_security_type) |   Optional (Required For WIFI Interface)   |
  |   0x0020   |  [learn:libraries:linx:spec:set_device_wifi_security_pw](learn:libraries:linx:spec:set_device_wifi_security_pw) |   Optional (Required For WIFI Interface)   |
  |   0x0021   |  [learn:libraries:linx:spec:get_device_wifi_security_pw](learn:libraries:linx:spec:get_device_wifi_security_pw) |   Optional (Required For WIFI Interface)   |
  |   0x0022   |  [learn:libraries:linx:spec:set_device_linx_max_baud](learn:libraries:linx:spec:set_device_linx_max_baud) |   Optional   |
  |   0x0023   |  [learn:libraries:linx:spec:get_device_linx_max_baud](learn:libraries:linx:spec:get_device_linx_max_baud) |   Optional   |
  |   0x0024   |  [learn:libraries:linx:spec:get_device_name](learn:libraries:linx:spec:get_device_name) |   Required  |
  |   0x0025   |  [learn:libraries:linx:spec:get_device_servo_chans](learn:libraries:linx:spec:get_device_servo_chans) |   Required  |
  |  0x0025 - 0x003F   | Reserved |    |
  |  Digital I/O   (0x0040 - 0x005F)  |  |    |
  |   0x0040   | [learn:libraries:linx:spec:digital_set_pin_mode](learn:libraries:linx:spec:digital_set_pin_mode)  |   Optional   |
  |   0x0041   | [learn:libraries:linx:spec:digital_write](learn:libraries:linx:spec:digital_write) |   Recommended   | 
  |   0x0042   | [learn:libraries:linx:spec:digital_read](learn:libraries:linx:spec:digital_read) |   Recommended   | 
  |   0x0043   | [learn:libraries:linx:spec:digital_write_square_wave](learn:libraries:linx:spec:digital_write_square_wave) |   Recommended   | 
  |   0x0044   | [learn:libraries:linx:spec:digital_read_pulse_width](learn:libraries:linx:spec:digital_read_pulse_width) |   Recommended   | 
  |   0x0045 - 0x005F  | Reserved |    |
  |  Analog I/O   (0x0060- 0x007F)  |  |    |
  |   0x0060  | [learn:libraries:linx:spec:analog_set_ref](learn:libraries:linx:spec:analog_set_ref) |   Optional   | 
  |   0x0061  | [learn:libraries:linx:spec:analog_get_ref](learn:libraries:linx:spec:analog_get_ref) |   Optional   | 
  |   0x0062  | [learn:libraries:linx:spec:analog_set_resolution](learn:libraries:linx:spec:analog_set_resolution) |   Optional   | 
  |   0x0063  | [learn:libraries:linx:spec:analog_get_resolution](learn:libraries:linx:spec:analog_get_resolution) |   Optional   | 
  |   0x0064  | [learn:libraries:linx:spec:analog_read](learn:libraries:linx:spec:analog_read) |   Recommended   | 
  |   0x0065  | [learn:libraries:linx:spec:analog_write](learn:libraries:linx:spec:analog_write) |   Optional   | 
  |   0x0066- 0x007F  | Reserved |    |
  |  PWM   (0x0080 - 0x009F)  |  |    |
  |   0x0080  | [learn:libraries:linx:spec:pwm_open](learn:libraries:linx:spec:pwm_open) |   Optional   |
  |   0x0081  | [learn:libraries:linx:spec:pwm_set_mode](learn:libraries:linx:spec:pwm_set_mode) |   Optional   |
  |   0x0082  | [learn:libraries:linx:spec:pwm_set_frequency](learn:libraries:linx:spec:pwm_set_frequency) |   Recommended   | 
  |   0x0083  | [learn:libraries:linx:spec:pwm_set_duty_cylce](learn:libraries:linx:spec:pwm_set_duty_cylce) |   Recommended   | 
  |   0x0084  | [learn:libraries:linx:spec:pwm_close](learn:libraries:linx:spec:pwm_close) |   Optional   |
  |   0x0085- 0x009F  | Reserved |     |
  |  Quadrature Encoder   (0x00A0- 0x00BF)  |  |    |
  |  0x00A0- 0x00BF  | Reserved |     |
  |  UART   (0x00C0- 0x00DF)  |  |    |
  |   0x00C0  | [learn:libraries:linx:spec:uart_open](learn:libraries:linx:spec:uart_open) |   Recommended   |
  |   0x00C1  | [learn:libraries:linx:spec:uart_set_baud_rate](learn:libraries:linx:spec:uart_set_baud_rate) |   Recommended   |
  |   0x00C2  | [learn:libraries:linx:spec:uart_bytes_available](learn:libraries:linx:spec:uart_bytes_available) |   Recommended   |
  |   0x00C3  | [learn:libraries:linx:spec:uart_read](learn:libraries:linx:spec:uart_read) |   Recommended   |
  |   0x00C4  | [learn:libraries:linx:spec:uart_write](learn:libraries:linx:spec:uart_write) |   Recommended   |
  |   0x00C5   | [learn:libraries:linx:spec:uart_close](learn:libraries:linx:spec:uart_close) |  Recommended   |
  |  0x00C6- 0x0DF  | Reserved |     |
  |  I2C   (0x00E0 - 0x00FF)  |  |    |
  |   0x00E0   | [learn:libraries:linx:spec:i2c_open_master](learn:libraries:linx:spec:i2c_open_master) |   Recommended   |
  |   0x00E1   | [learn:libraries:linx:spec:i2c_set_clock](learn:libraries:linx:spec:i2c_set_clock) |   Optional   | 
  |   0x00E2   | [learn:libraries:linx:spec:i2c_write](learn:libraries:linx:spec:i2c_write) |   Recommended   |
  |   0x00E3   | [learn:libraries:linx:spec:i2c_read](learn:libraries:linx:spec:i2c_read) |   Recommended   |
  |   0x00E4   | [learn:libraries:linx:spec:i2c_close](learn:libraries:linx:spec:i2c_close) |   Recommended   |
  |  0x00E5 - 0x00FF  | Reserved |     |
  |  SPI   (0x0100- 0x011F)  |  |    |
  |   0x0100  | [learn:libraries:linx:spec:spi_open](learn:libraries:linx:spec:spi_open) |   Recommended   |
  |   0x0101  | [learn:libraries:linx:spec:spi_set_bit_order](learn:libraries:linx:spec:spi_set_bit_order) |   Recommended   |
  |   0x0102  | [learn:libraries:linx:spec:spi_set_clock_rate](learn:libraries:linx:spec:spi_set_clock_rate) |   Recommended   |
  |   0x0103  | [learn:libraries:linx:spec:spi_set_mode](learn:libraries:linx:spec:spi_set_mode) |   Recommended   |
  |   0x0104  | [learn:libraries:linx:spec:spi_set_frame_size](learn:libraries:linx:spec:spi_set_frame_size) |   Legacy   |
  |   0x0105  | [learn:libraries:linx:spec:spi_set_cs_logic_level](learn:libraries:linx:spec:spi_set_cs_logic_level) |   Legacy   |
  |   0x0106  | [learn:libraries:linx:spec:spi_set_cs_pin](learn:libraries:linx:spec:spi_set_cs_pin) |   Legacy   |
  |   0x0107  | [learn:libraries:linx:spec:spi_write_read](learn:libraries:linx:spec:spi_write_read) |   Recommended   |
  |   0x0108 - 0x011F   | Reserved |     |
  |  CAN   (0x0120 - 0x013F )  |  |    |
  |  0x0120- 0x013F   | Reserved |   Optional   |
  |  Servo (0x0140 - 0x015F)  |  |    |
  |   0x0140  | [learn:libraries:linx:spec:servo_init](learn:libraries:linx:spec:servo_init) |   Recommended   |
  |   0x0141  | [learn:libraries:linx:spec:servo_set_pulse_width](learn:libraries:linx:spec:servo_set_pulse_width) |   Recommended   |
  |   0x0142  | [learn:libraries:linx:spec:servo_close](learn:libraries:linx:spec:servo_close) |   Recommended   |
  |  WS2812(0x0160 - 0x0167)  |  |    |
  |   0x0160  | [learn:libraries:linx:spec:ws2812_open](learn:libraries:linx:spec:ws2812_open) |   Optional   |
  |   0x0161  | [learn:libraries:linx:spec:ws2812_write_one_pixel](learn:libraries:linx:spec:ws2812_write_one_pixel) |   Optional   |
  |   0x0162  | [learn:libraries:linx:spec:ws2812_write_n_pixels](learn:libraries:linx:spec:ws2812_write_n_pixels) |   Optional   |
  |   0x0163  | [learn:libraries:linx:spec:ws2812_refresh](learn:libraries:linx:spec:ws2812_refresh) |   Optional   |
  |   0x0164  | [learn:libraries:linx:spec:ws2812_close](learn:libraries:linx:spec:ws2812_close) |   Optional   |
  |  Reserved   (0x0140- 0xFBFF)  |  |    |
  |  320 - 64511  | Reserved |  N/A  |
  |  User Commands   (0xFC00- 0xFFFF)  |  |    |
  |  0xFC00- 0xFFFF  | These values are reserve for 
 custom user commands and will 
 never be used in official LINX 
 packets. |  N/A  |