#  LINX Firmware Reference 

The LINX firmware provides a hardware abstraction layer for common peripherals and device functions making it easy for the end user to write easily portable code.  

##  Functions 
**Analog**
  * [AnalogRead()](analogread.md)
  * [AnalogSetRef()](analogsetref.md)

**Digital**  
  * [DigitalRead()](digitalread.md)
  * [DigitalReadPulseWidth()](digitalreadpulsewidth.md)
  * [DigitalWrite()](digitalwrite.md)
  * [DigitalWriteSquareWave()](digitalwritesquarewave.md)

**PWM**
  * [PwmSetDutyCycle()](pwmsetdutycycle.md)

**SPI**
  * [SpiOpenMaster()](spiopenmaster.md)
  * [SpiSetBitOrder()](spisetbitorder.md)
  * [SpiSetMode()](spisetmode.md)
  * [SpiSetSpeed()](spisetspeed.md)
  * [SpiWriteRead()](spiwriteread.md)

**I2C**
  * [I2cOpenMaster()](i2copenmaster.md)
  * [I2cSetSpeed()](i2csetspeed.md)
  * [I2cWrite()](i2cwrite.md)
  * [I2cRead()](i2cread.md)
  * [I2cClose()](i2cclose.md)

**UART**
  * [UartOpen()](uartopen.md)
  * [UartSetBaudRate()](uartsetbaudrate.md)
  * [UartGetBytesAvailable()](uartgetbytesavailable.md)
  * [UartRead()](uartread.md)
  * [UartWrite()](uartwrite.md)
  * [UartClose()](uartclose.md)

**Servo**
  * [ServoOpen()](servoopen.md)
  * [ServoSetPulseWidth()](servosetpulsewidth.md)
  * [ServoClose()](servoclose.md)

**WS2812**
  * [Ws2812Open()](ws2812open.md)
  * [Ws2812WriteOnePixel()](ws2812writeonepixel.md)
  * [Ws2812WriteNPixels()](ws2812writenpixels.md)
  * [Ws2812Refresh()](ws2812refresh.md)
  * [Ws2812Close()](ws2812close.md)

**General**
  * [ReverseBits()](reversebits.md)
  * [GetMilliSeconds()](getmilliseconds.md)
  * [GetSeconds()](getseconds.md)
  * [DelayMs()](delayms.md)
  * [NonVolatileWrite()](nonvolatilewrite.md)
  * [NonVolatileRead()](nonvolatileread.md)

**Debug**
  * [EnableDebug()](enabledebug.md)
  * [DebugPrint()](debugprint.md)
  * [DebugPrintPacket()](debugprintpacket.md)

##  Variables 
**Device Identification**
  * [DeviceFamily](devicefamily.md)
  * [DeviceID](deviceid.md)
  * [DeviceNameLen](devicenamelen.md)
  * [DeviceName](devicename.md)

**Constants**
  * [gpio-constants](gpio-constants.md) 
  * [analog-constants](analog-constants.md) 
  * [numeric-constants](numeric-constants.md) 
  * [bitorder-constants](bitorder-constants.md) 
  * [i2c-constants](i2c-constants.md) 
  * [nvs-constants](nvs-constants.md)

 
## Related Links

[learn:libraries:linx:reference:labview:start](learn:libraries:linx:reference:labview:start)

