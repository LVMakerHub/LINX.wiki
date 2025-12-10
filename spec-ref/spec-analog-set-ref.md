#  Analog Set Reference Voltage 

Set the device's analog input reference voltage.

#  LabVIEW 



#  Command Packet 

<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="97"><b>Set AI Reference</b></td></tr>
<tr><td>Description</td><td colspan="96">Set the device's analog input reference voltage.</td></tr>
<tr><td>Size</td><td colspan="96">12 Bytes</td></tr>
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
<td colspan="8"><center>11</center></td>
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
<td colspan="8"><center>PACKET SIZE : 0x07</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="16"><center>CMD : 0x0060</center></td>
<td colspan="8"><center>INT/EXT</center></td>
<td colspan="32"><center>VOLTAGE</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="96">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="96">Packet Size In Bytes</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="96">The Current Packet Number. This value increments with each new packet.</td></tr>
<tr><td><b>CMD</b></td><td colspan="96">Get AI Reference Command</td></tr>
<tr><td><b>INT/EXT</b></td><td colspan="96">0 = Default, 1 = Internal Reference, 2 = External</td></tr>
<tr><td><b>VOLTAGE</b></td><td colspan="96">Reference Voltage Value uV</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="96">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

#  LINX Target 




#  Response Packet 
<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="49"><b>Set AI Reference</b></td></tr>
<tr><td>Description</td><td colspan="48">LINX device's response to Set AI Reference Command.</td></tr>
<tr><td>Size</td><td colspan="48">Variable</td></tr>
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
<td colspan="8"><center>PACKET SIZE : 0x0A</center></td>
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
  |  0x81   |  Mode Not Supported (Internal / External)  |
  |  0x82   |  Value Not Supported (Internal / External)  |
See [learn:libraries:linx:spec:return_status](learn:libraries:linx:spec:return_status) for universal return statuses.

# Related Links
[learn:libraries:linx:spec:linx](learn:libraries:linx:spec:linx)