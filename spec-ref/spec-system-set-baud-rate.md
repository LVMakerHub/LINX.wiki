#  Set Baud Rate 

Set the baud rate of the serial channel used by the LINX device to communicate with the host.

#  LabVIEW 

## Developer Note 
 This command can be used as part of enumeration to use the highest baud rate possible.

#  Command Packet 

<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="89"><b>Set Baud Rate</b></td></tr>
<tr><td>Description</td><td colspan="88">Set the baud rate of the serial channel used by the LINX device to communicate with the host.</td></tr>
<tr><td>Size</td><td colspan="88">11 Bytes</td></tr>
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
<td colspan="8"><center>10</center></td>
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
<td colspan="8"><center>PACKET SIZE : 0x0B</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="16"><center>CMD : 0x0006</center></td>
<td colspan="32"><center>BAUD RATE</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="88">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="88">Packet Size In Bytes</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="88">The Current Packet Number. This value increments with each new packet.</td></tr>
<tr><td><b>CMD</b></td><td colspan="88">Flush Command.</td></tr>
<tr><td><b>BAUD RATE</b></td><td colspan="88">Baud rate for the LINX device to use to communicate with the host (U32).</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="88">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

#  LINX Target 
## Developer Note 
 Flush input and output buffers used for LINX communication.  For example Serial or TCP buffers.



#  Response Packet 
<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="81"><b>Set Baud Rate Response</b></td></tr>
<tr><td>Description</td><td colspan="80">LINX device's response to Set Baud Rate command.  Contains the time to delay before trying to reconnect to the device.</td></tr>
<tr><td>Size</td><td colspan="80">8 Bytes</td></tr>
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
<td colspan="8"><center>PACKET SIZE : 0x0A</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="32"><center>ACTUAL BAUD</center></td>
<td colspan="8"><center>STATUS</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="80">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="80">Total packet size in bytes.</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="80">The packet number of the packet that generated the response.</td></tr>
<tr><td><b>ACTUAL BAUD</b></td><td colspan="80">Actual Baud rate used by the LINX device (not all baud rates may be supported).</td></tr>
<tr><td><b>STATUS</b></td><td colspan="80">See Return Status section below.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="80">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

# Return Status
No function specific statuses.  See [learn:libraries:linx:spec:return_status](learn:libraries:linx:spec:return_status) for universal return statuses.

# Related Links
[learn:libraries:linx:spec:linx](learn:libraries:linx:spec:linx)