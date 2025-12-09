#  ServoClose() 
Close the specified servo channel(s).

## Syntax 
 
```c++
ServoClose(unsigned char numChans, unsigned char* channels);
```

 

**numChans**  
 The number of servo channels to open. 
 
 
**channels**  
 A pointer to the first element in a byte array containing the servo channels to close. 
 


## Returns

int [status](status.md)
##  Related Links 

  * [ServoOpen()](servoopen.md)
  * [ServoSetPulseWidth()](servosetpulsewidth.md)
  * [ServoClose()](servoclose.md)

  * [Firmware Reference](start.md)

