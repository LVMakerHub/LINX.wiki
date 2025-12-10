#  UART Read 

Read the specified number of bytes from the specified UART channel's receive buffer.

#  LabVIEW 



#  Command Packet 

<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="73"><b>UART Read</b></td></tr>
<tr><td>Description</td><td colspan="72">Read the specified number of bytes from the specified UART channel's receive buffer.</td></tr>
<tr><td>Size</td><td colspan="72">9 Bytes</td></tr>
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
</tr>
<tr>
<td colspan="8"><center>SoF : 0xFF</center></td>
<td colspan="8"><center>PACKET SIZE : 0x09</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="16"><center>CMD : 0x00C3</center></td>
<td colspan="8"><center>CHANNEL</center></td>
<td colspan="8"><center>NUM BYTES</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="72">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="72">Packet Size In Bytes</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="72">The Current Packet Number. This value increments with each new packet.</td></tr>
<tr><td><b>CMD</b></td><td colspan="72">UART Read Command</td></tr>
<tr><td><b>CHANNEL</b></td><td colspan="72">UART Channel Number</td></tr>
<tr><td><b>NUM BYTES</b></td><td colspan="72">The number of bytes to read from the UART's receive buffer.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="72">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

#  LINX Target 
## Developer Note 
 Open the specified I2C channel and join as master.



#  Response Packet 
<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="57"><b>UART Read Response</b></td></tr>
<tr><td>Description</td><td colspan="56">LINX device's response to UART Read command</td></tr>
<tr><td>Size</td><td colspan="56">Variable</td></tr>
<tr><td rowspan="3">Format</td>
<td colspan="8"><center>0</center></td>
<td colspan="8"><center>1</center></td>
<td colspan="8"><center>2</center></td>
<td colspan="8"><center>3</center></td>
<td colspan="8"><center>4</center></td>
<td colspan="8"><center>5</center></td>
<td colspan="8"><center>6</center></td>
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
</tr>
<tr>
<td colspan="8"><center>SoF : 0xFF</center></td>
<td colspan="8"><center>PACKET SIZE</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="8"><center>STATUS</center></td>
<td colspan="8"><center>DATA</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="56">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="56">Total packet size in bytes.</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="56">The packet number of the packet that generated the response.</td></tr>
<tr><td><b>STATUS</b></td><td colspan="56">See Return Status section below.</td></tr>
<tr><td><b>DATA</b></td><td colspan="56">Data from UART receive buffer.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="56">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

# Return Status
No function specific statuses.  See [learn:libraries:linx:spec:return_status](learn:libraries:linx:spec:return_status) for universal return statuses.

# Related Links
[learn:libraries:linx:spec:linx](learn:libraries:linx:spec:linx)