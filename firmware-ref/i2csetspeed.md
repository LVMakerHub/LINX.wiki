#  I2cSetSpeed() 
Set the clock speed of the specified I2C master channel.  This function will use the highest supported clock rate that is less than or equal to the specified clock rate.

## Syntax 
 
```c++
I2cSetSpeed(unsigned char channel, unsigned long speed, unsigned long* actualSpeed);
```

 

**channel**  
 The I2C master channel to open. 
 

**speed**  
 The desired clock rate in Hz. 
 

**actualSpeed**  
 A pointer to an unsigned long that will be set the the actual baud used. 
 


## Returns

int [status](status.md)
##  Related Links 

  * [I2cOpenMaster()](i2copenmaster.md)
  * [I2cSetSpeed()](i2csetspeed.md)
  * [I2cWrite()](i2cwrite.md)
  * [I2cRead()](i2cread.md)
  * [I2cClose()](i2cclose.md)

  * [Firmware Reference](start.md)

