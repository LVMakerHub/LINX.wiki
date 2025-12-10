#  UartGetBytesAvailable() 
Gets the number of data bytes available in the specified UART's receive buffer.

## Syntax 
 
```c++
UartGetBytesAvailable(unsigned char channel, unsigned char *numBytes) ;
```

 

**channel**  
 The UART channel to read from. 
 
 
**numBytes**  
 A pointer to an unsigned char to store the number of available data bytes in the UART's receive buffer. 
 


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

