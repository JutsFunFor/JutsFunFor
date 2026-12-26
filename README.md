<p>
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/header-mobile.svg">
    <img src="./assets/header.svg" width="100%" alt="JustForFun: bringing FPGA boards back to life">
  </picture>
</p>

<h3 align="center">They came without a manual. Now they have one.</h3>

<p align="center">
I take big FPGA boards with little or no documentation, find out how they are wired, and publish everything the next owner needs. Every number below was measured on real hardware.
</p>

<p align="center">
  <a href="https://github.com/JutsFunFor/alivu13p/releases"><kbd>&nbsp;⬇&nbsp; ready bitstreams&nbsp;</kbd></a>&nbsp;
  <a href="https://github.com/JutsFunFor/alivu13p"><kbd>&nbsp;ALIVU13P&nbsp;</kbd></a>&nbsp;
  <a href="https://github.com/JutsFunFor/xczu27dr-rfsoc"><kbd>&nbsp;XCZU27DR&nbsp;</kbd></a>
</p>

<br>

<p>
<a href="https://github.com/JutsFunFor/alivu13p">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/alivu13p-mobile.svg">
    <img src="./assets/alivu13p.svg" width="100%" alt="ALIVU13P, Virtex UltraScale+ XCVU13P with 12,288 multipliers on four dies. 8.6 million network frames looped inside the card, none wrong. 1.3 seconds to swap the logic over PCIe while the PC runs. 15.75 GiB of DDR4 written and read back, all correct.">
  </picture>
</a>
</p>

**A datacenter accelerator, bought second-hand.** Turn it into a [100G network card](https://github.com/JutsFunFor/alivu13p/tree/main/designs/09_corundum), [swap its logic over PCIe](https://github.com/JutsFunFor/alivu13p/tree/main/designs/07_coyote) without a reboot, or start with [one small design for each interface](https://github.com/JutsFunFor/alivu13p#projects). There is also an honest list of [what does not work](https://github.com/JutsFunFor/alivu13p/blob/main/STATUS.md).

<br>

<p>
<a href="https://github.com/JutsFunFor/xczu27dr-rfsoc">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/xczu27dr-mobile.svg">
    <img src="./assets/xczu27dr.svg" width="100%" alt="XCZU27DR, Zynq UltraScale+ RFSoC. A 375 MHz tone sent by a DAC and caught by an ADC in the right frequency bin. 10.3 Gb/s on each of 8 serial links, no bit errors seen. 12 of 12 DDR4 training steps passed.">
  </picture>
</a>
</p>

**A software radio and a computer on one chip.** [Send a tone and catch it again](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/adc-dac), [run eight fast serial links](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/qsfp), or [say hello over JTAG](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/jtag) first.

<br>

<p align="center">
<b>Got one of these, or another board with no manual?</b><br>
Open an issue and show what you see. If a repo saves you a week of guessing, a ⭐ helps the next owner find it.
</p>
