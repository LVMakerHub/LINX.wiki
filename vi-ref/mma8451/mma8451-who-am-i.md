

#   MMA8451 Who Am I 

 
Send Who Am I command to MMA8451.  This command is useful to ensure the correct slave address is used and that the device is out of reset.

![who-am-i.png](vi-ref/mma8451/who-am-i.png)

## Inputs

**I2C Channel** 
 
Specifies the I2C channel that the MMA8451 is connected to. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**I2C Slave Address (0)** 
 
Specifies the I2C slave address of the MMA8451. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**ID** 
 
Returns the response from the MMA8451 Who Am I command. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[close](vi-ref/mma8451/mma8451-close) 
 
[open](vi-ref/mma8451/mma8451-open) 
 
[read](vi-ref/mma8451/mma8451-read) 
 
[VI Reference](vi_start) 

