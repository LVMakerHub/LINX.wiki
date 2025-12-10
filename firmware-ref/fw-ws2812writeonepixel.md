#  Ws2812WriteOnePixel() 
Update a single pixel in the WS2812 chain and optionally refresh the chain.

## Syntax 
 
```c++
Ws2812WriteOnePixel(unsigned short pixelIndex, unsigned char red, unsigned char green, unsigned char blue, unsigned char refresh);
```

 

**pixelIndex**  
 The index of the WS2812 to update. For example 0 will update the first LED in the chain.
 
 
**red**  
 The red value 0-255. 
 

**green**  
 The green value 0-255. 
 

**blue**  
 The blue value 0-255. 
 

**refresh**  
 Refresh the light chain.
  * 0 - RGB values will be stored in memory but the light chain will not be updated to reflect the change.
  * 1 - RGB values will be stored in memory and the light chain will be updated to reflect the change immediatly.

 



## Returns

int [status](fw-status)
##  Related Links 

  * [Ws2812Open()](fw-ws2812open)
  * [Ws2812WriteOnePixel()](fw-ws2812writeonepixel)
  * [Ws2812WriteNPixels()](fw-ws2812writenpixels)
  * [Ws2812Refresh()](fw-ws2812refresh)
  * [Ws2812Close()](fw-ws2812close)

  * [Firmware Reference](firmware_start)

