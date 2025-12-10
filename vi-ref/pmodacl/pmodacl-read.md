

#   PmodACL Read 

 
Read acceleration data (in g's) from the PmodACL.

![read.png](vi-ref/pmodacl/read.png)

## Inputs

**I2C Channel (0)** 
 
Specifies the I2C channel that the PmodACL is connected to. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**I2C Slave Address** 
 
Specifies the I2C slave address of the PmodACL. 
 
 

**Resolution** 
 
Specifies current resolution setting of the PmodACL.  This value is used to convert the output from the PmodACL into g's. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Acceleration Data (g)** 
 
Returns a single point of acceleration data for the X, Y and Z axis. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[close](vi-ref/pmodacl/pmodacl-close) 
 
[open](vi-ref/pmodacl/pmodacl-open) 
 
[VI Reference](vi_start) 

