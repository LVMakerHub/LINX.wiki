

#   MPU60X0 Close 

 
Close the MPU60X0 and optionally close the I2C master.

![close.png](vi-ref/mpu60x0/close.png)

## Inputs

**Close I2C Master?** 
 
(Optional) If set to true the I2C master will also be closed after closing the MMA8451.  The default value is false. 
 
 

**I2C Channel (0)** 
 
Specifies the I2C channel that the MMA8451 is connected to. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**I2C Slave Address (0)** 
 
 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[open](open.md) 
 
[read](read.md) 
 
[set-clock-source](set-clock-source.md) 
 
[set-fullscale-accel-range](set-fullscale-accel-range.md) 
 
[set-fullscale-gyro-range](set-fullscale-gyro-range.md) 
 
[set-sleep-enabled](set-sleep-enabled.md) 
 
[VI Reference](../start.md) 

