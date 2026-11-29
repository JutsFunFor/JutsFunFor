<h1>
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/header-mobile.svg">
    <img src="./assets/header.svg" width="100%" alt="JutsFunFor — FPGA bring-up and computer vision">
  </picture>
</h1>

## Boards on my bench

**[XCZU27DR RFSoC](https://github.com/JutsFunFor/xczu27dr-rfsoc)**\
If you have this board, start with the [JTAG check](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/jtag). Each interface has its own script. The transceiver test took all eight lanes to 10.3125 Gbps with zero observed bit errors. [RF loopback test](https://github.com/JutsFunFor/xczu27dr-rfsoc/tree/main/adc-dac) · [Bench measurements](https://github.com/JutsFunFor/xczu27dr-rfsoc#what-was-actually-measured).

**[ALIVU13P accelerator](https://github.com/JutsFunFor/alivu13p)**\
On this second-hand card I checked two paths independently. Linux could move data to block RAM and UltraRAM over PCIe. Each of the four DDR4 channels passed 8,192 writes and 8,192 reads. [Test log](https://github.com/JutsFunFor/alivu13p/blob/main/docs/validation-2026-09-17.md).

## Is there coffee in the cup?

That was the question behind my Raspberry Pi camera project. I tried finding the outline in a cropped frame, then trained a small detector on images from the machines. [Compare the two approaches](https://github.com/JutsFunFor/coffee_detection).

I later worked on [YOLOv5 nozzle crops](https://github.com/JutsFunFor/yolov5-main), [event-driven kiosk cameras](https://github.com/JutsFunFor/yolo), and [streaming a camera feed to a browser](https://github.com/JutsFunFor/jsmpeg_streaming). For still images, I built a [CLIP workbench](https://github.com/JutsFunFor/CLIP-classification-web-app) to try a fine-tuned classifier on product photos.
