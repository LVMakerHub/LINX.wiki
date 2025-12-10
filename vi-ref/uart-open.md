

#   UART Open 

 
Open the UART channel with the specified baud rate.  If the LINX device has a single UART it is channel 0.  If the LINX device has more than one UART the logical first UART is channel 0, the next is channel 1, etc.

For example on myRIO:  
A/UART maps to LINX UART Channel 0  
B/UART maps to LINX UART Channel 1

![uart-open.png](vi-ref/uart-open.png)

## Inputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**UART Channel (0)** 
 
Specifies the UART channel to open. 
 
 

**Baud Rate (9600)** 
 
Specifies the UART baud rate to use. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Actual Baud** 
 
Returns the actual baud rate used (supported baud rates vary between LINX devices). 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[uart-close](vi-ref/uart-close) 
 
[uart-get-bytes-available](vi-ref/uart-get-bytes-available) 
 
[uart-read-byte-array](vi-ref/uart-read-byte-array) 
 
[uart-read-string](vi-ref/uart-read-string) 
 
[uart-set-baud-rate](vi-ref/uart-set-baud-rate) 
 
[uart-write-byte-array](vi-ref/uart-write-byte-array) 
 
[uart-write-string](vi-ref/uart-write-string) 
 
[VI Reference](vi_start) 

