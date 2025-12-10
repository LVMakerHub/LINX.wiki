

#   Servo Servo Set Pulse Width N Channels 

 
Set the pulse width of the specified servo channel.

A pulse width of 1500uS is typically the center point of rotation (90 degrees).  Most servos can rotate between 1000 and 2000 uS but the actual limits will vary depending on the specific servo.s

![servo-set-pulse-width-n-channels.png](vi-ref/servo/servo-set-pulse-width-n-channels.png)

## Inputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Servo Channels** 
 
Specifies the LINX device servo channels to update. 
 
 

**Pulse Widths (uS)** 
 
Specifies the pulse widths in uS to send to the servos.   A pulse width of 1500uS is typically the center point of rotation (90 degrees).  Most servos can rotate between 1000 and 2000 uS but the actual limits will vary depending on the specific servo. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[servo-close-n-channels](servo-close-n-channels.md) 
 
[servo-close-one-channel](servo-close-one-channel.md) 
 
[servo-open-n-channels](servo-open-n-channels.md) 
 
[servo-open-one-channel](servo-open-one-channel.md) 
 
[servo-set-pulse-width-one-channel](servo-set-pulse-width-one-channel.md) 
 
[VI Reference](../start.md) 

