#  ServoSetPulseWidth() 
Set the pulse width of the specified servo channel(s).

## Syntax 
 
```c++
ServoSetPulseWidth(unsigned char numChans, unsigned char* channels, unsigned short* pulseWidths);
```

 

**numChans**  
 The number of servo channels to open. 
 
 
**channels**  
 A pointer to the first element in a byte array containing the servo channels to set. 
 

**pulseWidths**  
 A pointer to the first element in an unsigned short array containing servo pulse width(s) in uS. 
 


## Returns

int [status](fw-status)
##  Related Links 

  * [ServoOpen()](fw-servoopen)
  * [ServoSetPulseWidth()](fw-servosetpulsewidth)
  * [ServoClose()](fw-servoclose)

  * [Firmware Reference](firmware_start)

