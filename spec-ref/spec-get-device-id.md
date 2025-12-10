#  Get Device ID 

Get the LINX device ID.

#  LabVIEW 

## Developer Note 
 This is used to identify each device and allow the host to load device specific config data without the user having to specify the target device

#  Command Packet 

<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="57"><b>Get Device ID</b></td></tr>
<tr><td>Description</td><td colspan="56">Get the LINX device ID.</td></tr>
<tr><td>Size</td><td colspan="56">7 Bytes</td></tr>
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
<td colspan="8"><center>PACKET SIZE : 0x07</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="16"><center>CMD : 0x0003</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="56">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="56">Packet Size In Bytes</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="56">The Current Packet Number. This value increments with each new packet.</td></tr>
<tr><td><b>CMD</b></td><td colspan="56">Flush Command.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="56">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

#  LINX Target 
## Developer Note 
 Return the device id.



#  Response Packet 
<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="65"><b>Get Device ID Response</b></td></tr>
<tr><td>Description</td><td colspan="64">LINX device's response to Get Device ID command</td></tr>
<tr><td>Size</td><td colspan="64">6 Bytes</td></tr>
<tr><td rowspan="3">Format</td>
<td colspan="8"><center>0</center></td>
<td colspan="8"><center>1</center></td>
<td colspan="8"><center>2</center></td>
<td colspan="8"><center>3</center></td>
<td colspan="8"><center>4</center></td>
<td colspan="8"><center>5</center></td>
<td colspan="8"><center>6</center></td>
<td colspan="8"><center>7</center></td>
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
</tr>
<tr>
<td colspan="8"><center>SoF : 0xFF</center></td>
<td colspan="8"><center>PACKET SIZE</center></td>
<td colspan="16"><center>PACKET NUM</center></td>
<td colspan="8"><center>STATUS</center></td>
<td colspan="8"><center>DEVICE FAMILY</center></td>
<td colspan="8"><center>DEVICE ID</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="64">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="64">Total packet size in bytes.</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="64">The packet number of the packet that generated the response.</td></tr>
<tr><td><b>STATUS</b></td><td colspan="64">See Return Status section below.</td></tr>
<tr><td><b>DEVICE FAMILY</b></td><td colspan="64">Device Family ID</td></tr>
<tr><td><b>DEVICE ID</b></td><td colspan="64">Unique Device ID</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="64">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

_ See [learn:libraries:linx:devices](learn:libraries:linx:devices) for device familty and device ID codes._ 


# Return Status
No function specific statuses.  See [learn:libraries:linx:spec:return_status](learn:libraries:linx:spec:return_status) for universal return statuses.

# Related Links
[learn:libraries:linx:spec:linx](learn:libraries:linx:spec:linx)