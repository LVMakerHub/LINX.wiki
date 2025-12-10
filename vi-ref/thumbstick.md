

#   Thumbstick 

 
Read the thumbstick position using two AI channels and thumbstick button using one DI channel.

![thumbstick.png](vi-ref/thumbstick.png)

## Inputs

**Analog Ref Override** 
 
(Optional) Specifies the analog voltage reference used to convert ADC ticks to voltage. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Thumbstick Configuration** 
 
Specifies the LINX device analog input channels that are connected to the two thumbstick axis and the LINX device digital input channel that is connected to the thumbstick button. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Thumbstick Data** 
 
Retruns the thumbstick X and Y axis values as voltages a the button value as a boolean. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[VI Reference](vi_start) 

