#  Set Digital Pin Mode 

Configures the specified digital pin(s) as input or output.

#  LabVIEW 

## Developer Note 
 The **Set DIO Pin Direction** VI takes an array of clusters.  Each cluster contains a U8 for the pin number and an enum for the direction (0=output / 1=input).  This will allow the user to configure/reconfigure an arbitrary number of pins in a single call. 

#  Command Packet 

<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="81"><b>Set DIO Pin Mode Command</b></td></tr>
<tr><td>Description</td><td colspan="80">Configures the specified digital pin(s) as input or output.</td></tr>
<tr><td>Size</td><td colspan="80">Variable</td></tr>
<tr><td rowspan="3">Format</td>
<td colspan="8"><center>0</center></td>
<td colspan="8"><center>1</center></td>
<td colspan="8"><center>2</center></td>
<td colspan="8"><center>3</center></td>
<td colspan="8"><center>4</center></td>
<td colspan="8"><center>5</center></td>
<td colspan="8"><center>6</center></td>
<td colspan="8"><center>7</center></td>
<td colspan="8"><center>8</center></td>
<td colspan="8"><center>9</center></td>
</tr>
<tr>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
</tr>
<tr>
<td colspan="8"><center>SoF : 0xFF</center></td>
<td colspan="8"><center>PACKET SIZE</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="16"><center>CMD : 0x0040</center></td>
<td colspan="8"><center>NUM PINS</center></td>
<td colspan="8"><center>PIN NUM(S)</center></td>
<td colspan="8"><center>DIR(s)</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="80">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="80">Packet Size In Bytes</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="80">The Current Packet Number. This value increments with each new packet or repeats for a multi packet command.</td></tr>
<tr><td><b>CMD</b></td><td colspan="80">Set Digital Pin Mode Command.</td></tr>
<tr><td><b>NUM PINS</b></td><td colspan="80">The number of pins to be configured.</td></tr>
<tr><td><b>PIN NUM(S)</b></td><td colspan="80">Variable Length. The DIO pin numbers to configure.  Each byte represents one pin number.</td></tr>
<tr><td><b>DIR(s)</b></td><td colspan="80">Variable Length. One bit per pin. 0=Input, 1=Output.  The MSB pin corresponds to the LSb of the MSB direction.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="80">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

#  LINX Target 
## Developer Note 
 Loop over each pin byte.  Set the direction of the pin based on the corresponding direction bit.

#  Response Packet 
<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="49"><b>Set DIO Pin Mode Response</b></td></tr>
<tr><td>Description</td><td colspan="48">LINX device's response to Set DIO Pin Mode Command</td></tr>
<tr><td>Size</td><td colspan="48">6 Bytes</td></tr>
<tr><td rowspan="3">Format</td>
<td colspan="8"><center>0</center></td>
<td colspan="8"><center>1</center></td>
<td colspan="8"><center>2</center></td>
<td colspan="8"><center>3</center></td>
<td colspan="8"><center>4</center></td>
<td colspan="8"><center>5</center></td>
</tr>
<tr>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
<td><center>7</center></td>
<td><center>6</center></td>
<td><center>5</center></td>
<td><center>4</center></td>
<td><center>3</center></td>
<td><center>2</center></td>
<td><center>1</center></td>
<td><center>0</center></td>
</tr>
<tr>
<td colspan="8"><center>SoF : 0xFF</center></td>
<td colspan="8"><center>PACKET SIZE</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="8"><center>STATUS</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="48">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="48">Total packet size in bytes.</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="48">The packet number of the packet that generated the response.</td></tr>
<tr><td><b>STATUS</b></td><td colspan="48">See Return Status section below.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="48">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

# Return Status
No function specific statuses.  See [learn:libraries:linx:spec:return_status](learn:libraries:linx:spec:return_status) for universal return statuses.

# Related Links
[learn:libraries:linx:spec:linx](learn:libraries:linx:spec:linx)