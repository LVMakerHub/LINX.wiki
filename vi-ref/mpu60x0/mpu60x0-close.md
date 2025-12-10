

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

[open](vi-ref/mpu60x0/mpu60x0-open) 
 
[read](vi-ref/mpu60x0/mpu60x0-read) 
 
[set-clock-source](vi-ref/mpu60x0/mpu60x0-set-clock-source) 
 
[set-fullscale-accel-range](vi-ref/mpu60x0/mpu60x0-set-fullscale-accel-range) 
 
[set-fullscale-gyro-range](vi-ref/mpu60x0/mpu60x0-set-fullscale-gyro-range) 
 
[set-sleep-enabled](vi-ref/mpu60x0/mpu60x0-set-sleep-enabled) 
 
[VI Reference](vi_start) 

