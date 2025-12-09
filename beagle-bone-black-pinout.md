# BeagleBone Black LINX Pinout

![BeagleBone Black LINX pinout diagram](beagle-bone-black-pinout.png)

Below is the default LINX mapping for the BeagleBone Black expansion headers. The tables preserve the original color coding so you can quickly distinguish power rails, UART/SPI/I²C buses, PWM outputs, analog inputs, and reserved pins.

## P9 Header

<table>
  <thead>
    <tr>
      <th colspan="4" style="text-align:center;">P9</th>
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
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
      <td style="text-align:center;">47</td>
      <td style="text-align:center;">48</td>
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
    </tr>
    <tr>
      <td style="background:#ffa500;color:#000;font-weight:600;text-align:center;">VDD_3v3</td>
      <td style="text-align:center;">49</td>
      <td style="text-align:center;">50</td>
      <td style="background:#ffa500;color:#000;font-weight:600;text-align:center;">VDD_3v3</td>
    </tr>
    <tr>
      <td style="background:#ff5252;color:#000;font-weight:600;text-align:center;">VDD_5v</td>
      <td style="text-align:center;">51</td>
      <td style="text-align:center;">52</td>
      <td style="background:#ff5252;color:#000;font-weight:600;text-align:center;">VDD_5v</td>
    </tr>
    <tr>
      <td style="background:#ff7043;color:#000;font-weight:600;text-align:center;">SYS_5v</td>
      <td style="text-align:center;">53</td>
      <td style="text-align:center;">54</td>
      <td style="background:#ff7043;color:#000;font-weight:600;text-align:center;">SYS_5v</td>
    </tr>
    <tr>
      <td style="background:#bdbdbd;color:#000;text-align:center;">PWR_BUT</td>
      <td style="text-align:center;">56</td>
      <td style="text-align:center;">55</td>
      <td style="background:#bdbdbd;color:#000;text-align:center;">SYS_RESET</td>
    </tr>
    <tr>
      <td style="background:#fff59d;color:#000;text-align:center;">UART4_RX</td>
      <td style="text-align:center;">57</td>
      <td style="text-align:center;">58</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_58</td>
    </tr>
    <tr>
      <td style="background:#fff59d;color:#000;text-align:center;">UART4_TX</td>
      <td style="text-align:center;">59</td>
      <td style="text-align:center;">60</td>
      <td style="background:#f8bbd0;color:#000;text-align:center;">PWM_60</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_61</td>
      <td style="text-align:center;">61</td>
      <td style="text-align:center;">62</td>
      <td style="background:#f8bbd0;color:#000;text-align:center;">PWM_62</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_SPI0_CS0</td>
      <td style="text-align:center;">63</td>
      <td style="text-align:center;">64</td>
      <td style="background:#81d4fa;color:#000;text-align:center;">SPI0_MOSI</td>
    </tr>
    <tr>
      <td style="background:#1e88e5;color:#fff;text-align:center;">I2C2_SCL</td>
      <td style="text-align:center;">65</td>
      <td style="text-align:center;">66</td>
      <td style="background:#1e88e5;color:#fff;text-align:center;">I2C2_SDA</td>
    </tr>
    <tr>
      <td style="background:#81d4fa;color:#000;text-align:center;">SPI0_MISO</td>
      <td style="text-align:center;">67</td>
      <td style="text-align:center;">68</td>
      <td style="background:#81d4fa;color:#000;text-align:center;">SPI0_SCLK</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_69</td>
      <td style="text-align:center;">69</td>
      <td style="text-align:center;">70</td>
      <td style="background:#fff59d;color:#000;text-align:center;">UART1_TX</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_PRU</td>
      <td style="text-align:center;">71</td>
      <td style="text-align:center;">72</td>
      <td style="background:#fff59d;color:#000;text-align:center;">UART1_RX</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_73</td>
      <td style="text-align:center;">73</td>
      <td style="text-align:center;">74</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">75</td>
      <td style="text-align:center;">76</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_76</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">77</td>
      <td style="text-align:center;">78</td>
      <td style="background:#e0e0e0;color:#000;text-align:center;">ADC_VDD</td>
    </tr>
    <tr>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_4</td>
      <td style="text-align:center;">79</td>
      <td style="text-align:center;">80</td>
      <td style="background:#e0e0e0;color:#000;text-align:center;">ADC_GND</td>
    </tr>
    <tr>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_6</td>
      <td style="text-align:center;">81</td>
      <td style="text-align:center;">82</td>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_5</td>
    </tr>
    <tr>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_2</td>
      <td style="text-align:center;">83</td>
      <td style="text-align:center;">84</td>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_3</td>
    </tr>
    <tr>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_0</td>
      <td style="text-align:center;">85</td>
      <td style="text-align:center;">86</td>
      <td style="background:#d1c4e9;color:#000;text-align:center;">AI_1</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_PRU</td>
      <td style="text-align:center;">87</td>
      <td style="text-align:center;">88</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_PRU</td>
    </tr>
    <tr>
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
      <td style="text-align:center;">89</td>
      <td style="text-align:center;">90</td>
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
    </tr>
    <tr>
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
      <td style="text-align:center;">91</td>
      <td style="text-align:center;">92</td>
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
    </tr>
  </tbody>
</table>

## P8 Header

<table>
  <thead>
    <tr>
      <th colspan="4" style="text-align:center;">P8</th>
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
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
      <td style="text-align:center;">1</td>
      <td style="text-align:center;">2</td>
      <td style="background:#000;color:#fff;text-align:center;">DGND</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
      <td style="text-align:center;">3</td>
      <td style="text-align:center;">4</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
      <td style="text-align:center;">5</td>
      <td style="text-align:center;">6</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_7</td>
      <td style="text-align:center;">7</td>
      <td style="text-align:center;">8</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_8</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_9</td>
      <td style="text-align:center;">9</td>
      <td style="text-align:center;">10</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_10</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_11</td>
      <td style="text-align:center;">11</td>
      <td style="text-align:center;">12</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_12</td>
    </tr>
    <tr>
      <td style="background:#f8bbd0;color:#000;text-align:center;">PWM_13</td>
      <td style="text-align:center;">13</td>
      <td style="text-align:center;">14</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_15</td>
      <td style="text-align:center;">15</td>
      <td style="text-align:center;">16</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_16</td>
    </tr>
    <tr>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_17</td>
      <td style="text-align:center;">17</td>
      <td style="text-align:center;">18</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_18</td>
    </tr>
    <tr>
      <td style="background:#f8bbd0;color:#000;text-align:center;">PWM_19</td>
      <td style="text-align:center;">19</td>
      <td style="text-align:center;">20</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
      <td style="text-align:center;">21</td>
      <td style="text-align:center;">22</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
      <td style="text-align:center;">23</td>
      <td style="text-align:center;">24</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_MMC</td>
      <td style="text-align:center;">25</td>
      <td style="text-align:center;">26</td>
      <td style="background:#c8e6c9;color:#000;text-align:center;">DIO_26</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">27</td>
      <td style="text-align:center;">28</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">29</td>
      <td style="text-align:center;">30</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">31</td>
      <td style="text-align:center;">32</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">33</td>
      <td style="text-align:center;">34</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">35</td>
      <td style="text-align:center;">36</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">37</td>
      <td style="text-align:center;">38</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">39</td>
      <td style="text-align:center;">40</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">41</td>
      <td style="text-align:center;">42</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">43</td>
      <td style="text-align:center;">44</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
    <tr>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
      <td style="text-align:center;">45</td>
      <td style="text-align:center;">46</td>
      <td style="background:#ffffff;color:#000;text-align:center;border:1px solid #ccc;">RESERVED_HDMI</td>
    </tr>
  </tbody>
</table>

<p style="font-size:0.9em;">
  <em>Color legend:</em>
  <span style="background:#ffa500;padding:0 0.4em;">&nbsp;</span> 3.3&nbsp;V,
  <span style="background:#ff5252;padding:0 0.4em;">&nbsp;</span> 5&nbsp;V / SYS&nbsp;5&nbsp;V,
  <span style="background:#fff59d;padding:0 0.4em;">&nbsp;</span> UART,
  <span style="background:#81d4fa;padding:0 0.4em;">&nbsp;</span> SPI,
  <span style="background:#1e88e5;color:#fff;padding:0 0.4em;">&nbsp;</span> I<sub>2</sub>C,
  <span style="background:#c8e6c9;padding:0 0.4em;">&nbsp;</span> LINX DIO,
  <span style="background:#f8bbd0;padding:0 0.4em;">&nbsp;</span> PWM,
  <span style="background:#d1c4e9;padding:0 0.4em;">&nbsp;</span> Analog input / ADC,
  <span style="background:#bdbdbd;padding:0 0.4em;">&nbsp;</span> Power control,
  <span style="background:#000;color:#fff;padding:0 0.4em;">&nbsp;</span> Ground,
  <span style="background:#fff;border:1px solid #ccc;padding:0 0.4em;">&nbsp;</span> Reserved / not connected.
</p>

> **Tip:** Many P8 pins remain reserved for MMC/HDMI by default. If you need additional I/O, disable the conflicting cape overlays in your BeagleBone Black device tree before repurposing those pins.
