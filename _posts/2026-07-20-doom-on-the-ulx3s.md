---
layout: post
title: "Doom on the ULX3S"
date: '2026-07-20'
author: gojimmypi
description: "Running the Doom video game on the Radiona ULX3S FPGA with the Hazard3 RISC-V processor and an HDMI display."
tags:
- Doom
- ULX3S
- FPGA
- Radiona
- Hazard3
- RISC-V
- HDMI
- WIP
---

This may be the first playable Doom to use [Luke Wren's Hazard3](https://github.com/Wren6991/Hazard3) soft
RISC-V processor with an HDMI Display on the [ULX3S](https://radiona.org/ulx3s/) FPGA dev board.

The doom source used here is the [ozkl/doomgeneric](https://github.com/ozkl/doomgeneric), a fork of
[John Carmack's Frame Buffer (fbDoom)](https://github.com/maximevince/fbDOOM), which is a fork of 
the original [John Carmack Frosted Doom](https://github.com/insane-adding-machines/DOOM)/


The Hazard3 is the same one used on the [Raspberry Pi RP2350](https://www.raspberrypi.com/products/rp2350/).

This is not the first Doom on the ULX3S.

## Hazard5 SoC for Doom

https://github.com/Wren6991/DOOMSoC

## PAWSv2

[PAWSv2](https://github.com/rob-ng15/PAWSv2) is a custom RISC-V computer implemented in 
[Silice](https://github.com/sylefeb/Silice) for the [ULX3S](https://radiona.org/ulx3s/). 
It has both RV32 and RV64 variants, SDRAM, multiple graphics layers, DMA-assisted graphics, HDMI output, audio, 
keyboard input, and an SD-card-based program loader. Its README explicitly instructs users to load the 
PAWSv2 ULX3S bitstream and software from the SD card.

Its Doom port:

- Is based on MC1-Doom
- Uses a 256-color framebuffer and the original Doom palette
- Uses the PAWSv2 DMA engine to update the screen
- Supports PC-speaker-style sound and later digital PCM samples
- Is described as playable with keyboard controls
- Has two screenshots and two linked demonstration video

## Bruno Levy's LiteX LiteOS Doom

Bruno [learn-fpga](https://github.com/BrunoLevy/learn-fpga/) repository contains a port of MC1-Doom to LiteOS running on an ULX3S LiteX SoC.

https://github.com/BrunoLevy/learn-fpga/tree/master/LiteX/software/Doom

## SpinalHDL Doom

https://github.com/SpinalHDL/buildroot-spinal-saxon/blob/main/configs/saxon_ulx3s_defconfig

https://github.com/SpinalHDL/buildroot-spinal-saxon/tree/main/patches/chocolate-doom


## DOoOM - Out-of-Order Machine

>DOoOM Out-Of-Order Machine is a RISC-V CPU with some interesting features:
>
>- Machine mode
>- M-extension: one cycle multiplication using 18x18 multipliers, and a 34 cycles division
>- D and I-cache using a modular cache pipeline, for the moment I and D ports are not synchronized, except using explicit zicbom instructions.
>- HDMI output using a frame-buffer and a 256 color palette
>- A SDRAM support using an AXI4 bridge
>- UART interrupts


https://github.com/RemyCiterin/DOoOM

## Others

- https://pdlloyd.com/blog/ulx3s-doom-01-introduction/  (did this get beyond step 1?)
 
## Links

- All things ULX3S: https://ulx3s.github.io/
- ULX3S at Crowd Supply: https://www.crowdsupply.com/radiona/ulx3s
- ULX3S at Mouser: https://www.mouser.com/c/?q=ulx3s
- mc1-doom: https://github.com/mbitsnbites/mc1-doom
- Building Chocolate Doom on Linux: https://www.chocolate-doom.org/wiki/index.php/Building_Chocolate_Doom_on_Linux_(generic)

