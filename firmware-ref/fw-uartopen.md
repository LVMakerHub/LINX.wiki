#  UartOpen() 
Open the specified UART channel.  The UART will be configured to use the highest supported baud rate that is less than or equal to the specified baud rate.

## Syntax 
 
```c++
UartOpen(unsigned char channel, unsigned long baudRate, unsigned long* actualBaud);
```

 

**channel**  
 The UART channel to open. 
 
 
**baudRate**  
 The desired baud rate for the UART. 
 

**actualBaud**  
 A pointer to an unsigned long that will be set to the actual baud rate used. 
 


## Returns

int [status](fw-status)
##  Related Links 

  * [UartOpen()](fw-uartopen)
  * [UartSetBaudRate()](fw-uartsetbaudrate)
  * [UartGetBytesAvailable()](fw-uartgetbytesavailable)
  * [UartRead()](fw-uartread)
  * [UartWrite()](fw-uartwrite)
  * [UartClose()](fw-uartclose)

  * [Firmware Reference](firmware_start)

