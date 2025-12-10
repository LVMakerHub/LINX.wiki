# Raspberry Pi 2 Model B LINX Pinout

![Raspberry Pi 2 Model B pinout diagram](raspberry-pi-2-b-pinout.png)

The figure above shows the default LINX mapping for the 40-pin GPIO header on the Raspberry Pi 2 Model B. Use this color-coded table as a quick reference when wiring sensors, actuators, or communication buses to a LINX-enabled LabVIEW project.

<table>
	<thead>
		<tr>
			<th colspan="4"  align="center">GPIO Header</th>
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
			<td bgcolor="#ffa500" align="center"><font color="#000"><strong>VDD_3v3</strong></font></td>
			<td align="center">1</td>
			<td align="center">2</td>
			<td bgcolor="#ff5252" align="center"><font color="#000"><strong>VDD_5v</strong></font></td>
		</tr>
		<tr>
			<td bgcolor="#1e88e5" align="center"><font color="#fff">I2C1_SDA</font></td>
			<td align="center">3</td>
			<td align="center">4</td>
			<td bgcolor="#ff5252" align="center"><font color="#000"><strong>VDD_5v</strong></font></td>
		</tr>
		<tr>
			<td bgcolor="#1e88e5" align="center"><font color="#fff">I2C1_SCL</font></td>
			<td align="center">5</td>
			<td align="center">6</td>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_7</font></td>
			<td align="center">7</td>
			<td align="center">8</td>
			<td bgcolor="#fff59d" align="center"><font color="#000">UART0_TX</font></td>
		</tr>
		<tr>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
			<td align="center">9</td>
			<td align="center">10</td>
			<td bgcolor="#fff59d" align="center"><font color="#000">UART0_RX</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_11</font></td>
			<td align="center">11</td>
			<td align="center">12</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_12</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_13</font></td>
			<td align="center">13</td>
			<td align="center">14</td>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_15</font></td>
			<td align="center">15</td>
			<td align="center">16</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_16</font></td>
		</tr>
		<tr>
			<td bgcolor="#ffa500" align="center"><font color="#000"><strong>VDD_3v3</strong></font></td>
			<td align="center">17</td>
			<td align="center">18</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_18</font></td>
		</tr>
		<tr>
			<td bgcolor="#81d4fa" align="center"><font color="#000">SPI0_MOSI</font></td>
			<td align="center">19</td>
			<td align="center">20</td>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
		</tr>
		<tr>
			<td bgcolor="#81d4fa" align="center"><font color="#000">SPI0_MISO</font></td>
			<td align="center">21</td>
			<td align="center">22</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_22</font></td>
		</tr>
		<tr>
			<td bgcolor="#81d4fa" align="center"><font color="#000">SPI0_CLK</font></td>
			<td align="center">23</td>
			<td align="center">24</td>
			<td bgcolor="#ffffff" align="center"><font color="#000">RESERVED_SPI0_CS0</font></td>
		</tr>
		<tr>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
			<td align="center">25</td>
			<td align="center">26</td>
			<td bgcolor="#ffffff" align="center"><font color="#000">RESERVED_SPI0_CS1</font></td>
		</tr>
		<tr>
			<td bgcolor="#ffffff" align="center"><font color="#000">RESERVED_I2C0_SDA</font></td>
			<td align="center">27</td>
			<td align="center">28</td>
			<td bgcolor="#ffffff" align="center"><font color="#000">RESERVED_I2C0_SCL</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_29</font></td>
			<td align="center">29</td>
			<td align="center">30</td>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_31</font></td>
			<td align="center">31</td>
			<td align="center">32</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_32</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_33</font></td>
			<td align="center">33</td>
			<td align="center">34</td>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_35</font></td>
			<td align="center">35</td>
			<td align="center">36</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_36</font></td>
		</tr>
		<tr>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_37</font></td>
			<td align="center">37</td>
			<td align="center">38</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_38</font></td>
		</tr>
		<tr>
			<td bgcolor="#000" align="center"><font color="#fff">DGND</font></td>
			<td align="center">39</td>
			<td align="center">40</td>
			<td bgcolor="#c8e6c9" align="center"><font color="#000">DIO_40</font></td>
		</tr>
	</tbody>
</table>

<table border="0">
	<thead>
		<tr>
			<th colspan="2" align="left">Color legend</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td width="18" bgcolor="#ffa500">&nbsp;</td>
			<td>3.3&nbsp;V</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#ff5252">&nbsp;</td>
			<td>5&nbsp;V</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#1e88e5">&nbsp;</td>
			<td>I<sub>2</sub>C</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#81d4fa">&nbsp;</td>
			<td>SPI</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#fff59d">&nbsp;</td>
			<td>UART</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#c8e6c9">&nbsp;</td>
			<td>LINX DIO</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#000000">&nbsp;</td>
			<td>Ground</td>
		</tr>
		<tr>
			<td width="18" bgcolor="#ffffff">&nbsp;</td>
			<td>Reserved</td>
		</tr>
	</tbody>
</table>

> **Tip:** Pins labeled as `RESERVED_*` or power rails should not be repurposed for general digital I/O. Keep power pins dedicated to supplying peripherals and always verify current draw before connecting new hardware.
