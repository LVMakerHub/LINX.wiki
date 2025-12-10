#  I2cWrite() 
Write data to the specified I2C bus.

## Syntax 
 
```c++
I2cWrite(unsigned char channel, unsigned char slaveAddress, unsigned char eofConfig, unsigned char numBytes, unsigned char* sendBuffer);
```

 

**channel**  
 The I2C master channel to open. 
 

**slaveAddress**  
 The 7-bit slave address of the I2C device to write to.  The R/W bit will be set automatically. 
 

**eofConfig**  
 End of frame configuration:
  * 0 - EOF_STOP - Stop
  * 1 - EOF_RESTART - Stop and restart
  * 2 - EOF_RESTART_NOSTOP - Restart with no stop
  * 3 - EOF_NOSTOP - No stop
 

**numBytes**  
 The number of bytes to write to the I2C channel. 
 

**sendBuffer**  
 A pointer to the first element in a byte array which contains the data to write to the I2C bus. 
 


## Returns

int [status](fw-status)
##  Related Links 

  * [I2cOpenMaster()](fw-i2copenmaster)
  * [I2cSetSpeed()](fw-i2csetspeed)
  * [I2cWrite()](fw-i2cwrite)
  * [I2cRead()](fw-i2cread)
  * [I2cClose()](fw-i2cclose)

  * [Firmware Reference](firmware_start)

