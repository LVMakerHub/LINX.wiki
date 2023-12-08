#  Ws2812Open() 
Create an WS2812 controller with the specified number of LEDs and data channel.

## Syntax 
 
```c++
Ws2812Open(unsigned short numLeds, unsigned char dataChan);
```

 

**numLeds**  
 The number of LEDs in the WS2812 chain. 
 
 
**dataChan**  
 The data channel to use for the WS2812 control signal.  Supported channels will vary by device. 
 


## Returns

int [status](status.md)
##  Related Links 

  * [Ws2812Open()](ws2812open.md)
  * [Ws2812WriteOnePixel()](ws2812writeonepixel.md)
  * [Ws2812WriteNPixels()](ws2812writenpixels.md)
  * [Ws2812Refresh()](ws2812refresh.md)
  * [Ws2812Close()](ws2812close.md)

  * [Firmware Reference](start.md)

