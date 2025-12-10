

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

[2d-bool-array-to-image-data-helper](2d-bool-array-to-image-data-helper.md) 
 
[channels-fgv](channels-fgv.md) 
 
[digilent-basic-io-shield---oled-config](digilent-basic-io-shield---oled-config.md) 
 
[digilent-basic-io-shield---oled-draw-bool-array](digilent-basic-io-shield---oled-draw-bool-array.md) 
 
[enable-charge-pump](enable-charge-pump.md) 
 
[open](open.md) 
 
[png-to-bool-array](png-to-bool-array.md) 
 
[set-com-hw-config](set-com-hw-config.md) 
 
[set-com-output-scan-direction](set-com-output-scan-direction.md) 
 
[set-display-on-off](set-display-on-off.md) 
 
[set-page](set-page.md) 
 
[set-segment-remap](set-segment-remap.md) 
 
[write-data](write-data.md) 
 
[VI Reference](../start.md) 

