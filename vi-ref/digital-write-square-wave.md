

#   Digital Write Square Wave 

 
Generate a square wave with the specified frequency for the specified duration.  myRIO uses  PWM channels for this function while most other devices use a DO channels.

Use a duration of 0 to generate output indefinatly.

Use a frequency of 0 to stop generating output.


![digital-write-square-wave.png](vi-ref/digital-write-square-wave.png)

## Inputs

**Duration (ms)** 
 
Specifies the duration in ms to generate the square wave.  Use a duration of 0 to generate output indefinatly. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Channel** 
 
Specifies the digital output channel on which to generate the square wave. 
 
 

**Frequency (Hz)** 
 
Specifies the ferquency of the square wave in Hz. Use a frequency of 0 to stop generating output. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[digital-close](digital-close.md) 
 
[digital-read-1-chan](digital-read-1-chan.md) 
 
[digital-read-n-chans](digital-read-n-chans.md) 
 
[digital-read-pulse-width](digital-read-pulse-width.md) 
 
[digital-write-1-chan](digital-write-1-chan.md) 
 
[digital-write-n-chans](digital-write-n-chans.md) 
 
[VI Reference](start.md) 

