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

int [status](fw-status)
##  Related Links 

  * [Ws2812Open()](fw-ws2812open)
  * [Ws2812WriteOnePixel()](fw-ws2812writeonepixel)
  * [Ws2812WriteNPixels()](fw-ws2812writenpixels)
  * [Ws2812Refresh()](fw-ws2812refresh)
  * [Ws2812Close()](fw-ws2812close)

  * [Firmware Reference](firmware_start)

