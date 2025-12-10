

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

[2d-bool-array-to-image-data-helper](vi-ref/ssd1306/ssd1306-2d-bool-array-to-image-data-helper) 
 
[channels-fgv](vi-ref/ssd1306/ssd1306-channels-fgv) 
 
[digilent-basic-io-shield---oled-config](vi-ref/ssd1306/ssd1306-digilent-basic-io-shield---oled-config) 
 
[digilent-basic-io-shield---oled-draw-bool-array](vi-ref/ssd1306/ssd1306-digilent-basic-io-shield---oled-draw-bool-array) 
 
[enable-charge-pump](vi-ref/ssd1306/ssd1306-enable-charge-pump) 
 
[png-to-bool-array](vi-ref/ssd1306/ssd1306-png-to-bool-array) 
 
[set-column-address-range](vi-ref/ssd1306/ssd1306-set-column-address-range) 
 
[set-com-hw-config](vi-ref/ssd1306/ssd1306-set-com-hw-config) 
 
[set-com-output-scan-direction](vi-ref/ssd1306/ssd1306-set-com-output-scan-direction) 
 
[set-display-on-off](vi-ref/ssd1306/ssd1306-set-display-on-off) 
 
[set-page](vi-ref/ssd1306/ssd1306-set-page) 
 
[set-segment-remap](vi-ref/ssd1306/ssd1306-set-segment-remap) 
 
[write-data](vi-ref/ssd1306/ssd1306-write-data) 
 
[VI Reference](vi_start) 

