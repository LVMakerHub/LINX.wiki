

#   SSD1306 Open 

 
Open the SPI master, initialize the SSD1306 and bring it out of reset.

<b>SPI Channel </b> specifies the SPI master that the SSD1306 is connected to.

<b>SPI CS Channel </b>specifies the LINX device DO channel to use as chip select.

<b>VDD Channel </b>specifies the LINX device DO channel that controls the SSD1306 VDD.

<b>VBAT Channel </b>specifies the LINX device DO channel that controls the SSD1306 VBAT input.

<b>RESET Channel </b>specifies the LINX device DO channel that controls the SSD1306 reset input.

<b>DC Channel </b>specifies the LINX device DO channel that controls the SSD1306 DC input.

![open.png](vi-ref/ssd1306/open.png)

## Inputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**SSD1306 Channels** 
 
Specify LINX device channels to use with the SSD1306 

  * SPI Channel specifies the SPI master that the SSD1306 is connected to.
  * SPI CS Channel specifies the LINX device DO channel to use as chip select.
  * VDD Channel specifies the LINX device DO channel that controls the SSD1306 VDD.
  * VBAT Channel specifies the LINX device DO channel that controls the SSD1306 VBAT input.
  * RESET Channel specifies the LINX device DO channel that controls the SSD1306 reset input.
  * DC Channel specifies the LINX device DO channel that controls the SSD1306 DC input. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[2d-bool-array-to-image-data-helper](2d-bool-array-to-image-data-helper.md) 
 
[channels-fgv](channels-fgv.md) 
 
[digilent-basic-io-shield---oled-config](digilent-basic-io-shield---oled-config.md) 
 
[digilent-basic-io-shield---oled-draw-bool-array](digilent-basic-io-shield---oled-draw-bool-array.md) 
 
[enable-charge-pump](enable-charge-pump.md) 
 
[png-to-bool-array](png-to-bool-array.md) 
 
[set-column-address-range](set-column-address-range.md) 
 
[set-com-hw-config](set-com-hw-config.md) 
 
[set-com-output-scan-direction](set-com-output-scan-direction.md) 
 
[set-display-on-off](set-display-on-off.md) 
 
[set-page](set-page.md) 
 
[set-segment-remap](set-segment-remap.md) 
 
[write-data](write-data.md) 
 
[VI Reference](../start.md) 

