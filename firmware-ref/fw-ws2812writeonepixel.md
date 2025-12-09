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

int [status](status.md)
##  Related Links 

  * [Ws2812Open()](ws2812open.md)
  * [Ws2812WriteOnePixel()](ws2812writeonepixel.md)
  * [Ws2812WriteNPixels()](ws2812writenpixels.md)
  * [Ws2812Refresh()](ws2812refresh.md)
  * [Ws2812Close()](ws2812close.md)

  * [Firmware Reference](start.md)

