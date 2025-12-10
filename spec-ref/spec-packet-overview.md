#  LINX Packet Structure 

A LINX command packet is variable size and consists of a start of frame (SoF), the packet size (bytes), a 16-bit packet number, a 16-bit command byte, a variable number of argument bytes and a checksum.  A LINX packet is limited to 60 bytes total and can contain up to 54 bytes of data. LINX packets are sent MSB first.


<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="65"><b>Command Packet</b></td></tr>
<tr><td>Description</td><td colspan="64">The structure of a generic LINX command packet (sent from LabVIEW).</td></tr>
<tr><td>Size</td><td colspan="64">Variable</td></tr>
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
<td colspan="16"><center>CMD</center></td>
<td colspan="8"><center>ARG</center></td>
<td colspan="8"><center>CHECKSUM</center></td>
</tr>
<tr><td><b>SoF</b></td><td colspan="64">Start of Frame.  Always 0xFF.</td></tr>
<tr><td><b>PACKET SIZE</b></td><td colspan="64">Total packet size in bytes.</td></tr>
<tr><td><b>PACKET NUM</b></td><td colspan="64">The Current Packet Number.  This value increments with each new packet or repeats for a multi packet command.</td></tr>
<tr><td><b>CMD</b></td><td colspan="64">The command byte is used to tell the LINX target which operation to perform</td></tr>
<tr><td><b>ARG</b></td><td colspan="64">Arguments for the given command.  Variable length.</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="64">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>

A LINX response packet is sent from the target to LabVIEW.  The LINX response packet structure is described below.

<table border="1px solid black" style="border-collapse: collapse"><tbody>
<tr><td colspan="57"><b>Response Packet</b></td></tr>
<tr><td>Description</td><td colspan="56">The structure of a generic LINX response packet (sent from LINX target).</td></tr>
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
<tr><td><b>STATUS</b></td><td colspan="56">Indicates the target status.  This byte is used to return any error generated by the call.</td></tr>
<tr><td><b>DATA</b></td><td colspan="56">Return data (if any).</td></tr>
<tr><td><b>CHECKSUM</b></td><td colspan="56">Checksum.  Computed by adding all of the bytes in the packet in U8 form ignoring rollover.</td></tr>
</tbody></table>


## Packet Number
Packet numbering is handled by the host, starting with 0 and increment with each new transaction.  Multiple byte transactions will use a single packet number to indicate their grouping.  When the target generates a response to a LINX packet the response packet number will match the corresponding command packet number.  This could eventually (but will not initially) be used for asynchronous communication.  The host will ensure that a response is received for every command packet.

##  Related Links 
[LINX Spec](learn:libraries:linx:spec:linx)
