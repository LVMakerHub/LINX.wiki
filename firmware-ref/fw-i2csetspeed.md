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

int [status](fw-status)
##  Related Links 

  * [I2cOpenMaster()](fw-i2copenmaster)
  * [I2cSetSpeed()](fw-i2csetspeed)
  * [I2cWrite()](fw-i2cwrite)
  * [I2cRead()](fw-i2cread)
  * [I2cClose()](fw-i2cclose)

  * [Firmware Reference](firmware_start)

