

#   PmodALS Read 

 
Read the arbitrary light intensity from the PmodALS (0-100).

![read.png](vi-ref/pmodals/read.png)

## Inputs

**SPI Channel (0)** 
 
Specifies the LINX device SPI channel connected to the PmodALS. 
 
 

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**CS Channel** 
 
Specifies the LINX digital input channel connected to the PmodALS chip select pin. 
 
 

**Error In** 
 
Describes error conditions that occur before this node runs. This input provides standard error in functionality. 
 
 


## Outputs

**LINX Resource** 
 
Contains LINX connection resources. 
 
 

**Light Level (%)** 
 
Returns the relative light intensity from the PmodALS in arbitrary units from 0 to 100 with 100 being the maximum light intensity. 
 
 

**Erro Out** 
 
Contains error information. This output provides standard error out functionality.  
 
 


##  Related Links 

[open](vi-ref/pmodals/pmodals-open) 
 
[VI Reference](vi_start) 

