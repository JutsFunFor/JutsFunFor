<h1>
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/header-mobile.svg">
    <img src="./assets/header.svg" width="100%" alt="JustForFun: bringing FPGA boards back to life">
  </picture>
</h1>

**Big FPGA boards often arrive with little more than a photo.** I work out how they are wired, test every interface on the real hardware, and publish what the next owner needs: checked pins, small designs that work, and bitstreams ready to load.

<p>
  <a href="https://github.com/JutsFunFor/alivu13p"><img src="./assets/alivu13p.jpg" width="49%" alt="ALIVU13P accelerator card with a Virtex UltraScale+ XCVU13P and two QSFP28 cages"></a>
  <a href="https://github.com/JutsFunFor/xczu27dr-rfsoc"><img src="./assets/xczu27dr.jpg" width="49%" alt="XCZU27DR RFSoC board with cables from its DAC outputs to its ADC inputs"></a>
</p>

## [ALIVU13P](https://github.com/JutsFunFor/alivu13p): a datacenter accelerator, second-hand

Virtex UltraScale+ **XCVU13P** · 1.7 M LUTs · 12,288 DSPs · 16 GB DDR4 · 2 × QSFP28 · PCIe Gen3

| Try it | What it did on my card |
|---|---|
| 🌐 [Corundum 100G network card](https://github.com/JutsFunFor/alivu13p/tree/main/designs/09_corundum) | 8.6 million frames through both ports in internal loopback, none wrong |
| 🐺 [Coyote v2, the FPGA operating system](https://github.com/JutsFunFor/alivu13p/tree/main/designs/07_coyote) | swaps a whole shell over PCIe in 1.3 s and an app in 0.5 s, while the PC keeps running |
| 🔌 [One small design for each interface](https://github.com/JutsFunFor/alivu13p#projects) | PCIe, DDR4, QSFP28, clocks and flash all pass; one command tests them on your card |

**[Download the bitstreams](https://github.com/JutsFunFor/alivu13p/releases)** · [What was tested, and what does not work](https://github.com/JutsFunFor/alivu13p/blob/main/STATUS.md)

## [XCZU27DR](https://github.com/JutsFunFor/xczu27dr-rfsoc): a software radio and a computer on one chip

Zynq UltraScale+ **RFSoC** · ADCs and DACs on the FPGA · Arm cores · DDR4 · 2 × QSFP

| Try it | What it did on my board |
|---|---|
| 📡 [Send a tone and catch it again](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/adc-dac) | 125 MHz and 375 MHz, each in exactly the right frequency bin |
| ⚡ [Eight fast serial links](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/qsfp) | 10.3125 Gb/s on every lane, no bit errors seen |
| 🔍 [First contact over JTAG](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/jtag) | the place to start with a new board |

[All measurements](https://github.com/JutsFunFor/xczu27dr-rfsoc#what-was-actually-measured)

---

**Have one of these boards, or a different one with no manual?** Open an issue and show what you see. And if a repository saves you a week of guessing, a ⭐ helps the next owner find it.
