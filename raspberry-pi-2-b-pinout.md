# Raspberry Pi 2 Model B LINX Pinout

![Raspberry Pi 2 Model B pinout diagram](raspberry-pi-2-b-pinout.png)

The figure above shows the default LINX mapping for the 40-pin GPIO header on the Raspberry Pi 2 Model B. Use this color-coded table as a quick reference when wiring sensors, actuators, or communication buses to a LINX-enabled LabVIEW project.

<table>
<thead>
<tr>
<th align="center" colspan="4">GPIO Header</th>
</tr>
<tr>
<th>Left Pin</th>
<th>Pin</th>
<th>Pin</th>
<th>Right Pin</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center"><img alt="ffa500" height="14" src="assets/color-chips/ffa500.png" width="14"/>  <strong>VDD_3v3</strong></td>
<td align="center">1</td>
<td align="center">2</td>
<td align="center"><img alt="ff5252" height="14" src="assets/color-chips/ff5252.png" width="14"/>  <strong>VDD_5v</strong></td>
</tr>
<tr>
<td align="center"><img alt="1e88e5" height="14" src="assets/color-chips/1e88e5.png" width="14"/>  I2C1_SDA</td>
<td align="center">3</td>
<td align="center">4</td>
<td align="center"><img alt="ff5252" height="14" src="assets/color-chips/ff5252.png" width="14"/>  <strong>VDD_5v</strong></td>
</tr>
<tr>
<td align="center"><img alt="1e88e5" height="14" src="assets/color-chips/1e88e5.png" width="14"/>  I2C1_SCL</td>
<td align="center">5</td>
<td align="center">6</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_7</td>
<td align="center">7</td>
<td align="center">8</td>
<td align="center"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/>  UART0_TX</td>
</tr>
<tr>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">9</td>
<td align="center">10</td>
<td align="center"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/>  UART0_RX</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_11</td>
<td align="center">11</td>
<td align="center">12</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_12</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_13</td>
<td align="center">13</td>
<td align="center">14</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_15</td>
<td align="center">15</td>
<td align="center">16</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_16</td>
</tr>
<tr>
<td align="center"><img alt="ffa500" height="14" src="assets/color-chips/ffa500.png" width="14"/>  <strong>VDD_3v3</strong></td>
<td align="center">17</td>
<td align="center">18</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_18</td>
</tr>
<tr>
<td align="center"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/>  SPI0_MOSI</td>
<td align="center">19</td>
<td align="center">20</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/>  SPI0_MISO</td>
<td align="center">21</td>
<td align="center">22</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_22</td>
</tr>
<tr>
<td align="center"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/>  SPI0_CLK</td>
<td align="center">23</td>
<td align="center">24</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_SPI0_CS0</td>
</tr>
<tr>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">25</td>
<td align="center">26</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_SPI0_CS1</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_I2C0_SDA</td>
<td align="center">27</td>
<td align="center">28</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_I2C0_SCL</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_29</td>
<td align="center">29</td>
<td align="center">30</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_31</td>
<td align="center">31</td>
<td align="center">32</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_32</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_33</td>
<td align="center">33</td>
<td align="center">34</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_35</td>
<td align="center">35</td>
<td align="center">36</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_36</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_37</td>
<td align="center">37</td>
<td align="center">38</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_38</td>
</tr>
<tr>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">39</td>
<td align="center">40</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_40</td>
</tr>
</tbody>
</table>
<table border="0">
<thead>
<tr>
<th align="left" colspan="2">Color legend</th>
</tr>
</thead>
<tbody>
<tr>
<td width="18"><img alt="ffa500" height="14" src="assets/color-chips/ffa500.png" width="14"/> </td>
<td>3.3 V</td>
</tr>
<tr>
<td width="18"><img alt="ff5252" height="14" src="assets/color-chips/ff5252.png" width="14"/> </td>
<td>5 V</td>
</tr>
<tr>
<td width="18"><img alt="1e88e5" height="14" src="assets/color-chips/1e88e5.png" width="14"/> </td>
<td>I<sub>2</sub>C</td>
</tr>
<tr>
<td width="18"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/> </td>
<td>SPI</td>
</tr>
<tr>
<td width="18"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/> </td>
<td>UART</td>
</tr>
<tr>
<td width="18"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/> </td>
<td>LINX DIO</td>
</tr>
<tr>
<td width="18"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> </td>
<td>Ground</td>
</tr>
<tr>
<td width="18"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/> </td>
<td>Reserved</td>
</tr>
</tbody>
</table>

&gt; **Tip:** Pins labeled as `RESERVED_*` or power rails should not be repurposed for general digital I/O. Keep power pins dedicated to supplying peripherals and always verify current draw before connecting new hardware.
