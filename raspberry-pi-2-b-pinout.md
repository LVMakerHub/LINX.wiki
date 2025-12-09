# Raspberry Pi 2 Model B LINX Pinout

![Raspberry Pi 2 Model B pinout diagram](raspberry-pi-2-b-pinout.png)

The figure above shows the default LINX mapping for the 40-pin GPIO header on the Raspberry Pi 2 Model B. Use this color-coded table as a quick reference when wiring sensors, actuators, or communication buses to a LINX-enabled LabVIEW project.

<table>
	<thead>
		<tr>
			<th colspan="4" style="text-align:center;">GPIO Header</th>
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
			<td style="background:#ffa500;color:#000;font-weight:600;text-align:center;">VDD_3v3</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">2</td>
			<td style="background:#ff5252;color:#000;font-weight:600;text-align:center;">VDD_5v</td>
		</tr>
		<tr>
			<td style="background:#1e88e5;color:#fff;text-align:center;">I2C1_SDA</td>
			<td style="text-align:center;">3</td>
			<td style="text-align:center;">4</td>
			<td style="background:#ff5252;color:#000;font-weight:600;text-align:center;">VDD_5v</td>
		</tr>
		<tr>
			<td style="background:#1e88e5;color:#fff;text-align:center;">I2C1_SCL</td>
			<td style="text-align:center;">5</td>
			<td style="text-align:center;">6</td>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_7</td>
			<td style="text-align:center;">7</td>
			<td style="text-align:center;">8</td>
			<td style="background:#fff59d;color:#000;text-align:center;">UART0_TX</td>
		</tr>
		<tr>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
			<td style="text-align:center;">9</td>
			<td style="text-align:center;">10</td>
			<td style="background:#fff59d;color:#000;text-align:center;">UART0_RX</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_11</td>
			<td style="text-align:center;">11</td>
			<td style="text-align:center;">12</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_12</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_13</td>
			<td style="text-align:center;">13</td>
			<td style="text-align:center;">14</td>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_15</td>
			<td style="text-align:center;">15</td>
			<td style="text-align:center;">16</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_16</td>
		</tr>
		<tr>
			<td style="background:#ffa500;color:#000;font-weight:600;text-align:center;">VDD_3v3</td>
			<td style="text-align:center;">17</td>
			<td style="text-align:center;">18</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_18</td>
		</tr>
		<tr>
			<td style="background:#81d4fa;color:#000;text-align:center;">SPI0_MOSI</td>
			<td style="text-align:center;">19</td>
			<td style="text-align:center;">20</td>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
		</tr>
		<tr>
			<td style="background:#81d4fa;color:#000;text-align:center;">SPI0_MISO</td>
			<td style="text-align:center;">21</td>
			<td style="text-align:center;">22</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_22</td>
		</tr>
		<tr>
			<td style="background:#81d4fa;color:#000;text-align:center;">SPI0_CLK</td>
			<td style="text-align:center;">23</td>
			<td style="text-align:center;">24</td>
			<td style="background:#ffffff;color:#000;text-align:center;">RESERVED_SPI0_CS0</td>
		</tr>
		<tr>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
			<td style="text-align:center;">25</td>
			<td style="text-align:center;">26</td>
			<td style="background:#ffffff;color:#000;text-align:center;">RESERVED_SPI0_CS1</td>
		</tr>
		<tr>
			<td style="background:#ffffff;color:#000;text-align:center;">RESERVED_I2C0_SDA</td>
			<td style="text-align:center;">27</td>
			<td style="text-align:center;">28</td>
			<td style="background:#ffffff;color:#000;text-align:center;">RESERVED_I2C0_SCL</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_29</td>
			<td style="text-align:center;">29</td>
			<td style="text-align:center;">30</td>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_31</td>
			<td style="text-align:center;">31</td>
			<td style="text-align:center;">32</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_32</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_33</td>
			<td style="text-align:center;">33</td>
			<td style="text-align:center;">34</td>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_35</td>
			<td style="text-align:center;">35</td>
			<td style="text-align:center;">36</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_36</td>
		</tr>
		<tr>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_37</td>
			<td style="text-align:center;">37</td>
			<td style="text-align:center;">38</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_38</td>
		</tr>
		<tr>
			<td style="background:#000;color:#fff;text-align:center;">DGND</td>
			<td style="text-align:center;">39</td>
			<td style="text-align:center;">40</td>
			<td style="background:#c8e6c9;color:#000;text-align:center;">DIO_40</td>
		</tr>
	</tbody>
</table>

<p style="font-size:0.9em;">
	<em>Color legend:</em>
	<span style="background:#ffa500;padding:0 0.4em;">&nbsp;</span> 3.3&nbsp;V,
	<span style="background:#ff5252;padding:0 0.4em;">&nbsp;</span> 5&nbsp;V,
	<span style="background:#1e88e5;color:#fff;padding:0 0.4em;">&nbsp;</span> I<sub>2</sub>C,
	<span style="background:#81d4fa;padding:0 0.4em;">&nbsp;</span> SPI,
	<span style="background:#fff59d;padding:0 0.4em;">&nbsp;</span> UART,
	<span style="background:#c8e6c9;padding:0 0.4em;">&nbsp;</span> LINX DIO,
	<span style="background:#000;color:#fff;padding:0 0.4em;">&nbsp;</span> Ground,
	<span style="background:#fff;padding:0 0.4em;border:1px solid #ccc;">&nbsp;</span> Reserved.
</p>

> **Tip:** Pins labeled as `RESERVED_*` or power rails should not be repurposed for general digital I/O. Keep power pins dedicated to supplying peripherals and always verify current draw before connecting new hardware.
