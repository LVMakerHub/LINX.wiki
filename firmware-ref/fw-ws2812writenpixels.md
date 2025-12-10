#  Ws2812WriteNPixels() 
Update an arbitrary number of consecutive WS2812 lights in a chain.

## Syntax 
 
```c++
Ws2812WriteNPixels(unsigned short startPixel, unsigned short numPixels, unsigned char* data, unsigned char refresh);
```

 

**startPixel**  
 The index of the first WS2812 to update.
 
 
**numPixels**  
 The number of consecutive pixels to update. 
 

**data**  
 A pointer to an unsigned byte array containing the new RGB values of the WS2812s to update. 
 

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

~