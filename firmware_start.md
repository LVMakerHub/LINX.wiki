#  LINX Firmware Reference 

The LINX firmware provides a hardware abstraction layer for common peripherals and device functions making it easy for the end user to write easily portable code.  

##  Functions 
**Analog**
  * [AnalogRead()](fw-analogread)
  * [AnalogSetRef()](fw-analogsetref)

**Digital**  
  * [DigitalRead()](fw-digitalread)
  * [DigitalReadPulseWidth()](fw-digitalreadpulsewidth)
  * [DigitalWrite()](fw-digitalwrite)
  * [DigitalWriteSquareWave()](fw-digitalwritesquarewave)

**PWM**
  * [PwmSetDutyCycle()](fw-pwmsetdutycycle)

**SPI**
  * [SpiOpenMaster()](fw-spiopenmaster)
  * [SpiSetBitOrder()](fw-spisetbitorder)
  * [SpiSetMode()](fw-spisetmode)
  * [SpiSetSpeed()](fw-spisetspeed)
  * [SpiWriteRead()](fw-spiwriteread)

**I2C**
  * [I2cOpenMaster()](fw-i2copenmaster)
  * [I2cSetSpeed()](fw-i2csetspeed)
  * [I2cWrite()](fw-i2cwrite)
  * [I2cRead()](fw-i2cread)
  * [I2cClose()](fw-i2cclose)

**UART**
  * [UartOpen()](fw-uartopen)
  * [UartSetBaudRate()](fw-uartsetbaudrate)
  * [UartGetBytesAvailable()](fw-uartgetbytesavailable)
  * [UartRead()](fw-uartread)
  * [UartWrite()](fw-uartwrite)
  * [UartClose()](fw-uartclose)

**Servo**
  * [ServoOpen()](fw-servoopen)
  * [ServoSetPulseWidth()](fw-servosetpulsewidth)
  * [ServoClose()](fw-servoclose)

**WS2812**
  * [Ws2812Open()](fw-ws2812open)
  * [Ws2812WriteOnePixel()](fw-ws2812writeonepixel)
  * [Ws2812WriteNPixels()](fw-ws2812writenpixels)
  * [Ws2812Refresh()](fw-ws2812refresh)
  * [Ws2812Close()](fw-ws2812close)

**General**
  * [ReverseBits()](fw-reversebits)
  * [GetMilliSeconds()](fw-getmilliseconds)
  * [GetSeconds()](fw-getseconds)
  * [DelayMs()](fw-delayms)
  * [NonVolatileWrite()](fw-nonvolatilewrite)
  * [NonVolatileRead()](fw-nonvolatileread)

**Debug**
  * [EnableDebug()](fw-enabledebug)
  * [DebugPrint()](fw-debugprint)
  * [DebugPrintPacket()](fw-debugprintpacket)

##  Variables 
**Device Identification**
  * [DeviceFamily](fw-devicefamily)
  * [DeviceID](fw-deviceid)
  * [DeviceNameLen](fw-devicenamelen)
  * [DeviceName](fw-devicename)

**Constants**
  * [gpio-constants](fw-gpio-constants) 
  * [analog-constants](fw-analog-constants) 
  * [numeric-constants](fw-numeric-constants) 
  * [bitorder-constants](fw-bitorder-constants) 
  * [i2c-constants](fw-i2c-constants) 
  * [nvs-constants](fw-nvs-constants)

 
## Related Links

[learn:libraries:linx:reference:labview:start](learn:libraries:linx:reference:labview:start)

