

#   Analog Read 1 Chan 

 
Read the value of the specified analog input channel.

![analog-read-1-chan.png](vi-ref/analog-read-1-chan.png)

## Inputs

**Analog Ref Override (V)** 
 
(Optional) Allows the analog reference voltage used to convert ADC ticks to volts to be overridden. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Analog Channel** 
 
Specifies the analog channel to read from. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Voltage** 
 
Returns the analog value in volts. 
 
 

**AI Ref** 
 
Returns the device's current analog input reference voltage. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[analog-read-n-chans](analog-read-n-chans.md) 
 
[analog-set-reference-voltage](analog-set-reference-voltage.md) 
 
[analog-write-1-chan](analog-write-1-chan.md) 
 
[analog-write-n-chans](analog-write-n-chans.md) 
 
[VI Reference](start.md) 

