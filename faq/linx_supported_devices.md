# LINX Supported Devices

The tables below list various devices, their respective LINX **Device Family** and **Device ID** codes and the current LINX support status for the device.

If you'd like to request support for a devices please post in the [LINX forums](https://forums.ni.com/t5/Hobbyist-Toolkit/bd-p/linx-toolkit).

## National Instruments
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x00|0x00|NI myRIO-1900|Yes|Deployed|
|0x00|0x01|NI myRIO-1950|Yes|Deployed

## Digilent
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x01|0x00|Uno32|Yes|Serial WIFI|
|0x01|0x01|uC32|Yes|Serial WIFI
|0x01|0x02|Max32|Yes|Serial Ethernet
|0x01|0x03|WF32|Yes|Serial WIFI
|0x01|0x04|WiFire|No|N/A
|0x01|0x05|Pro MX4|No|N/A
|0x01|0x06|Pro MX7|No|N/A

## Arduino
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x02|0x00|Uno|Yes	|Serial
|0x02|0x01|Mega2560|Yes|Serial
|0x02|0x02|Leonardo|Yes|Serial
|0x02|0x03|Due|No|N/A
|0x02|0x04|Yun|No|N/A
|0x02|0x05|Nano|Beta|N/A
|0x02|0x06|Pro Mini|No|N/A
|0x02|0x07|Pro|No|N/A
|0x02|0x08|Fio|No|N/A
|0x02|0x09|Pro Micro|Beta|Serial

## PJRC
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x03	|0x00	|Teensy 1.0	|No	|Serial
|0x03	|0x01	|Teensy 2.0	|No	|Serial
|0x03	|0x02	|Teensy 3.0	|Beta	|Serial
|0x03	|0x03	|Teensy 3.1	|Beta	|Serial
|0x03	|0x04	|Teensy++	|No	|Serial

## Raspberry PI
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x04	|0x00|Raspberry Pi Model A|No	|TCP
|0x04	|0x01|Raspberry Pi Model B|No	|TCP
|0x04	|0x02|Raspberry Pi Model B+|No	|TCP
|0x04	|0x03|Raspberry Pi 2 Model B|Beta	|UART/TCP

## Sparkfun
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x05	|0x00	|RedBoard	|Yes	|Serial

## TI
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x06	|0x00	|TM4C123G	|Alpha	|Serial
|0x06	|0x01	|BeagleBone Black	|Beta	|Serial/TCP

## Espressif
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0x07	|0x00	|Sparkfun ESP8266 Thing	|Alpha	|Serial/Wifi

## Unknown Device
|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0xFE	|0x00	|Unknown Device	|No	|–

## Custom
The Custom family id (0xFF) is reserved for users to create custom firmware that is not intended to be integrated in to a released version of LINX. Using the custom family ensures that no offically supported LINX device family will conflict with your custom device firmware ID.

|Device Family|Device ID|Device Name|Supported|Interfaces|
|----|----|----|----|----|
|0xFF	|–	|\<Device Name\>	|No	|\<Interfaces\>


## Related Links
[LINX](../Main.md)
