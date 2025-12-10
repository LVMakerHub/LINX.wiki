

#   PmodBT2 WriteRead 

 
Optionally send a command to the PmodBT2, then read the specified number of bytes from the PmodBT2.

![writeread.png](vi-ref/pmodbt2/writeread.png)

## Inputs

**Add <n>?** 
 
 
 
 

**Command to Send** 
 
Command to be sent to the PmodBT2 
 
 

**LINX Resource** 
 
Contains LINX connection resources 
 
 

**UART Channel (0)** 
 
Specifies the UART Channel that the PmodBT2 is connected to. 
 
 

**Send Command** 
 
Sends command written in the command to send control. 
 
 

**Error In** 
 
Describes error conditions that occur before this node
runs. This input provides standard error in functionality. 
 
 

**Bytes to Read** 
 
Number of bytes to read from the bluetooth connection 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Data** 
 
Data from the PmodBT2 
 
 

**Error Out** 
 
Contains error information.  This output provides standard error out functionality. 
 
 


##  Related Links 

[close](vi-ref/pmodbt2/pmodbt2-close) 
 
[open](vi-ref/pmodbt2/pmodbt2-open) 
 
[VI Reference](vi_start) 

