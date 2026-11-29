<picture>
  <source media="(max-width: 600px)" srcset="./assets/readme/bench-mobile.svg">
  <img src="./assets/readme/bench.svg" width="100%" alt="JutsFunFor — FPGA bring-up and embedded vision. XCZU27DR RF loopback at 125 and 375 MHz.">
</picture>

I bring up FPGA boards one interface at a time and publish the scripts I use to test them. On the vision side, I started with a coffee machine and a camera. Could a Raspberry Pi tell whether there was coffee in the cup?

## On the bench

### XCZU27DR RFSoC

I sent a different tone down each DAC cable so I could tell the return paths apart. The ADCs picked up **125 MHz on VIN01** and **375 MHz on VIN23**. A separate transceiver test ran all eight GTY lanes at 10.3125 Gbps with zero observed bit errors.

[Run the first JTAG check](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/jtag) · [Reproduce the RF loopback](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/adc-dac)

### ALIVU13P accelerator card

On this second-hand Virtex UltraScale+ card, I verified DMA transfers from Linux to BRAM and UltraRAM. To check the DDR4 independently, I ran **8,192 writes and 8,192 reads per channel** across all four channels. The status table records the hardware result for each interface.

[Read the validation log](https://github.com/JutsFunFor/alivu13p/blob/main/docs/validation-2026-09-17.md) · [Check interface status](https://github.com/JutsFunFor/alivu13p/blob/main/STATUS.md)

<details>
<summary>See both boards</summary>

<a href="https://github.com/JutsFunFor/xczu27dr-rfsoc"><img src="https://raw.githubusercontent.com/JutsFunFor/xczu27dr-rfsoc/main/board.jpg" width="49%" alt="XCZU27DR on the bench with SMA loopback cables attached"></a>
<a href="https://github.com/JutsFunFor/alivu13p"><img src="https://raw.githubusercontent.com/JutsFunFor/alivu13p/main/board.png" width="49%" alt="ALIVU13P accelerator card with PCIe connector and QSFP28 cages"></a>

</details>

## Camera experiments

- **Coffee in the cup.** I compared classical image processing with a small TensorFlow detector on the Pi, then explored nozzle-specific crops with YOLOv5. [Raspberry Pi experiment](https://github.com/JutsFunFor/coffee_detection) · [YOLOv5 detector](https://github.com/JutsFunFor/yolov5-main)
- **Kiosk cameras.** A NATS message triggers YOLOv8 inference on the latest RTSP frame. A separate JSMpeg example shows how to watch a camera feed from a browser. [YOLOv8 service](https://github.com/JutsFunFor/yolo) · [Browser streaming](https://github.com/JutsFunFor/jsmpeg_streaming)
- **Product photos.** I fine-tuned CLIP on labeled appliance images and built a web app to try the resulting classifier on individual photos. [CLIP workbench](https://github.com/JutsFunFor/CLIP-classification-web-app)
