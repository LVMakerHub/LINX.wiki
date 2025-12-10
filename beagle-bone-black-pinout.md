# BeagleBone Black LINX Pinout

![BeagleBone Black LINX pinout diagram](beagle-bone-black-pinout.png)

Below is the default LINX mapping for the BeagleBone Black expansion headers. The tables preserve the original color coding so you can quickly distinguish power rails, UART/SPI/I²C buses, PWM outputs, analog inputs, and reserved pins.

## P9 Header

<table>
<thead>
<tr>
<th align="center" colspan="4">P9</th>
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
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">47</td>
<td align="center">48</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="ffa500" height="14" src="assets/color-chips/ffa500.png" width="14"/>  <strong>VDD_3v3</strong></td>
<td align="center">49</td>
<td align="center">50</td>
<td align="center"><img alt="ffa500" height="14" src="assets/color-chips/ffa500.png" width="14"/>  <strong>VDD_3v3</strong></td>
</tr>
<tr>
<td align="center"><img alt="ff5252" height="14" src="assets/color-chips/ff5252.png" width="14"/>  <strong>VDD_5v</strong></td>
<td align="center">51</td>
<td align="center">52</td>
<td align="center"><img alt="ff5252" height="14" src="assets/color-chips/ff5252.png" width="14"/>  <strong>VDD_5v</strong></td>
</tr>
<tr>
<td align="center"><img alt="ff7043" height="14" src="assets/color-chips/ff7043.png" width="14"/>  <strong>SYS_5v</strong></td>
<td align="center">53</td>
<td align="center">54</td>
<td align="center"><img alt="ff7043" height="14" src="assets/color-chips/ff7043.png" width="14"/>  <strong>SYS_5v</strong></td>
</tr>
<tr>
<td align="center"><img alt="bdbdbd" height="14" src="assets/color-chips/bdbdbd.png" width="14"/>  PWR_BUT</td>
<td align="center">56</td>
<td align="center">55</td>
<td align="center"><img alt="bdbdbd" height="14" src="assets/color-chips/bdbdbd.png" width="14"/>  SYS_RESET</td>
</tr>
<tr>
<td align="center"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/>  UART4_RX</td>
<td align="center">57</td>
<td align="center">58</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_58</td>
</tr>
<tr>
<td align="center"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/>  UART4_TX</td>
<td align="center">59</td>
<td align="center">60</td>
<td align="center"><img alt="f8bbd0" height="14" src="assets/color-chips/f8bbd0.png" width="14"/>  PWM_60</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_61</td>
<td align="center">61</td>
<td align="center">62</td>
<td align="center"><img alt="f8bbd0" height="14" src="assets/color-chips/f8bbd0.png" width="14"/>  PWM_62</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_SPI0_CS0</td>
<td align="center">63</td>
<td align="center">64</td>
<td align="center"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/>  SPI0_MOSI</td>
</tr>
<tr>
<td align="center"><img alt="1e88e5" height="14" src="assets/color-chips/1e88e5.png" width="14"/>  I2C2_SCL</td>
<td align="center">65</td>
<td align="center">66</td>
<td align="center"><img alt="1e88e5" height="14" src="assets/color-chips/1e88e5.png" width="14"/>  I2C2_SDA</td>
</tr>
<tr>
<td align="center"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/>  SPI0_MISO</td>
<td align="center">67</td>
<td align="center">68</td>
<td align="center"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/>  SPI0_SCLK</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_69</td>
<td align="center">69</td>
<td align="center">70</td>
<td align="center"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/>  UART1_TX</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_PRU</td>
<td align="center">71</td>
<td align="center">72</td>
<td align="center"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/>  UART1_RX</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_73</td>
<td align="center">73</td>
<td align="center">74</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">75</td>
<td align="center">76</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_76</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">77</td>
<td align="center">78</td>
<td align="center"><img alt="e0e0e0" height="14" src="assets/color-chips/e0e0e0.png" width="14"/>  ADC_VDD</td>
</tr>
<tr>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_4</td>
<td align="center">79</td>
<td align="center">80</td>
<td align="center"><img alt="e0e0e0" height="14" src="assets/color-chips/e0e0e0.png" width="14"/>  ADC_GND</td>
</tr>
<tr>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_6</td>
<td align="center">81</td>
<td align="center">82</td>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_5</td>
</tr>
<tr>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_2</td>
<td align="center">83</td>
<td align="center">84</td>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_3</td>
</tr>
<tr>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_0</td>
<td align="center">85</td>
<td align="center">86</td>
<td align="center"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/>  AI_1</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_PRU</td>
<td align="center">87</td>
<td align="center">88</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_PRU</td>
</tr>
<tr>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">89</td>
<td align="center">90</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">91</td>
<td align="center">92</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
</tbody>
</table>

## P8 Header

<table>
<thead>
<tr>
<th align="center" colspan="4">P8</th>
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
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
<td align="center">1</td>
<td align="center">2</td>
<td align="center"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> DGND</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
<td align="center">3</td>
<td align="center">4</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
<td align="center">5</td>
<td align="center">6</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_7</td>
<td align="center">7</td>
<td align="center">8</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_8</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_9</td>
<td align="center">9</td>
<td align="center">10</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_10</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_11</td>
<td align="center">11</td>
<td align="center">12</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_12</td>
</tr>
<tr>
<td align="center"><img alt="f8bbd0" height="14" src="assets/color-chips/f8bbd0.png" width="14"/>  PWM_13</td>
<td align="center">13</td>
<td align="center">14</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_15</td>
<td align="center">15</td>
<td align="center">16</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_16</td>
</tr>
<tr>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_17</td>
<td align="center">17</td>
<td align="center">18</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_18</td>
</tr>
<tr>
<td align="center"><img alt="f8bbd0" height="14" src="assets/color-chips/f8bbd0.png" width="14"/>  PWM_19</td>
<td align="center">19</td>
<td align="center">20</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
<td align="center">21</td>
<td align="center">22</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
<td align="center">23</td>
<td align="center">24</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_MMC</td>
<td align="center">25</td>
<td align="center">26</td>
<td align="center"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/>  DIO_26</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">27</td>
<td align="center">28</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">29</td>
<td align="center">30</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">31</td>
<td align="center">32</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">33</td>
<td align="center">34</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">35</td>
<td align="center">36</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">37</td>
<td align="center">38</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">39</td>
<td align="center">40</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">41</td>
<td align="center">42</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">43</td>
<td align="center">44</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
</tr>
<tr>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
<td align="center">45</td>
<td align="center">46</td>
<td align="center"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/>  RESERVED_HDMI</td>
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
<td>5 V / SYS 5 V</td>
</tr>
<tr>
<td width="18"><img alt="fff59d" height="14" src="assets/color-chips/fff59d.png" width="14"/> </td>
<td>UART</td>
</tr>
<tr>
<td width="18"><img alt="81d4fa" height="14" src="assets/color-chips/81d4fa.png" width="14"/> </td>
<td>SPI</td>
</tr>
<tr>
<td width="18"><img alt="1e88e5" height="14" src="assets/color-chips/1e88e5.png" width="14"/> </td>
<td>I<sub>2</sub>C</td>
</tr>
<tr>
<td width="18"><img alt="c8e6c9" height="14" src="assets/color-chips/c8e6c9.png" width="14"/> </td>
<td>LINX DIO</td>
</tr>
<tr>
<td width="18"><img alt="f8bbd0" height="14" src="assets/color-chips/f8bbd0.png" width="14"/> </td>
<td>PWM</td>
</tr>
<tr>
<td width="18"><img alt="d1c4e9" height="14" src="assets/color-chips/d1c4e9.png" width="14"/> </td>
<td>Analog input / ADC</td>
</tr>
<tr>
<td width="18"><img alt="bdbdbd" height="14" src="assets/color-chips/bdbdbd.png" width="14"/> </td>
<td>Power control</td>
</tr>
<tr>
<td width="18"><img alt="000000" height="14" src="assets/color-chips/000000.png" width="14"/> </td>
<td>Ground</td>
</tr>
<tr>
<td width="18"><img alt="ffffff" height="14" src="assets/color-chips/ffffff.png" width="14"/> </td>
<td>Reserved / not connected</td>
</tr>
</tbody>
</table>

&gt; **Tip:** Many P8 pins remain reserved for MMC/HDMI by default. If you need additional I/O, disable the conflicting cape overlays in your BeagleBone Black device tree before repurposing those pins.
