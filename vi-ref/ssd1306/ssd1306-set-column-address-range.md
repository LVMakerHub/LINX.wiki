

#   SSD1306 Set Column Address Range 

 
Set the column address range of the SSD1306.

When the column address pointer finishes accessing the Column End Address it is reset back to the Column Start Address.

![set-column-address-range.png](vi-ref/ssd1306/set-column-address-range.png)

## Inputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Column Start Address** 
 
Specifies the column start address.  When the column address pointer finishes accessing the end column address it is reset back to the Column Start Address. 
 
 

**Column End Address** 
 
Specifies the column end address.  When the column address pointer finishes accessing this address it is returned to the Column Start Address. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Error Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[2d-bool-array-to-image-data-helper](ssd1306-2d-bool-array-to-image-data-helper) 
 
[channels-fgv](ssd1306-channels-fgv) 
 
[digilent-basic-io-shield---oled-config](ssd1306-digilent-basic-io-shield---oled-config) 
 
[digilent-basic-io-shield---oled-draw-bool-array](ssd1306-digilent-basic-io-shield---oled-draw-bool-array) 
 
[enable-charge-pump](ssd1306-enable-charge-pump) 
 
[open](ssd1306-open) 
 
[png-to-bool-array](ssd1306-png-to-bool-array) 
 
[set-com-hw-config](ssd1306-set-com-hw-config) 
 
[set-com-output-scan-direction](ssd1306-set-com-output-scan-direction) 
 
[set-display-on-off](ssd1306-set-display-on-off) 
 
[set-page](ssd1306-set-page) 
 
[set-segment-remap](ssd1306-set-segment-remap) 
 
[write-data](ssd1306-write-data) 
 
[VI Reference](vi_start) 

