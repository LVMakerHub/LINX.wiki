#  SpiSetBitOrder() 
Sets the bit order (MSb first or LSb first) of the specified SPI master.

## Syntax 
 
```c++
SpiSetBitOrder(unsigned char channel, unsigned char bitOrder);
```

 

**channels**  
 The SPI master channel to configure. 
 

**bitOrder**  
 The bit order:
  * 0 - LSb First
  * 1 - MSb First
 


## Returns

int [status](status.md)
##  Related Links 

  * [SpiOpenMaster()](spiopenmaster.md)
  * [SpiSetBitOrder()](spisetbitorder.md)
  * [SpiSetMode()](spisetmode.md)
  * [SpiSetSpeed()](spisetspeed.md)
  * [SpiWriteRead()](spiwriteread.md)

  * [Firmware Reference](start.md)

