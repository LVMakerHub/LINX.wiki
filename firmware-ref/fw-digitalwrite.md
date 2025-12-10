#  DigitalWrite() 
Writes values to the specified digital output channel(s).

## Syntax 
 
```c++
DigitalWrite(unsigned char numChans, unsigned char* channels, unsigned char* values);
```

 

**numChans**  
 The number of digital output channels to write to. 
 
 
**channels**  
 A pointer to the first element in a byte array containing the digital channels to write to. 
 

**values**  
 A pointer to the first element in an unsigned byte array that contains the bit packed digital values to write.

## Returns

int [status](fw-status)
##  Related Links 

  * [DigitalRead()](fw-digitalread)
  * [DigitalReadPulseWidth()](fw-digitalreadpulsewidth)
  * [DigitalWrite()](fw-digitalwrite)
  * [DigitalWriteSquareWave()](fw-digitalwritesquarewave)

  * [Firmware Reference](firmware_start)

