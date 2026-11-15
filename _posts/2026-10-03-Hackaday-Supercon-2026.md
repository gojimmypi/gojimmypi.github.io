---
layout: post
title: "Hackaday Supercon 2026"
permalink: /Hackaday-Supercon-2026/
redirect_from:
  - /hackaday-supercon-2026/
description: "Hackaday Supercon 2026 in Pasadena, CA."
date: '2026-10-03'
author: gojimmypi
tags:
- Hazard3
- Doom
- ULX3S
- ULX4M
- ULX5M
- ESP32
- Hackaday
- Supercon
- Verilog
---

## The Road to DOOM on an FPGA - Building a Soft-Logic Computer with Open Source Tools

Notes and slides from Supercon 2026 in Pasadena, CA.

[https://hackaday.io/superconference](https://hackaday.io/superconference/)

[![The Road To Doom](../images/The-Road-To-Doom.png)](https://www.youtube.com/watch?v=QcHnc027RgA&t=71s)

[slides](../docs/The-Road-to-DOOM-on-an-FPGA.pdf)

Additional related links for more information on Hazard3 Doom, ULX3S, and more:

## Demo

- [ULX4M Doom Video Clip](https://www.youtube.com/shorts/4TTZ9huWvjI) ULX5M Doom Video Clip

## Hazard3

The core of the Hazard3 Doom project.

- [github.com/Wren6991/Hazard3](https://github.com/Wren6991/Hazard3) Luke's Hazard3; 3-stage RISC-V processor, included in Hazard3 Doom as a submodule.
- [wren.wtf/hazard3/doc](https://wren.wtf/hazard3/doc/) Luke's Hazard3 RISC-V Documentation.
- [Hazard3 Pipeline Stages](https://wren.wtf/hazard3/doc/?utm_source=chatgpt.com#_pipeline_stages) - Fetch, Execute, Memory
- [RISC-V JTAG Debugging](https://gojimmypi.github.io/RISCV-JTAG-Softcore-debugging/) some of my JTAG debugging notes
- [Notes for Hazard3 RISC-V with JTAG](https://gojimmypi.github.io/Hazard3-FPGA-SOFT-CPU-RISCV-JTAG/) in particular my WSL X-Windows tips

## Hazard3-Doom Stable

All open source, even the hardware.

- [github.com/ulx3s/Hazard3-Doom](https://github.com/ulx3s/Hazard3-Doom)
- [hazard3-doom.readthedocs.io](https://hazard3-doom.readthedocs.io/)
- [ulx3s.github.io/Hazard3-Doom/](https://ulx3s.github.io/Hazard3-Doom/) web device tool
- [ulx3s.github.io/ulx-doom](https://ulx3s.github.io/ulx-doom) A single page walk-through of Hazard3 Doom setup.

My WIP:

- [gojimmypi/Hazard3-Doom (develop branch)](https://github.com/gojimmypi/Hazard3-Doom/tree/develop)
- [hazard3-doom-gojimmypi-develop.readthedocs.io](https://hazard3-doom-gojimmypi-develop.readthedocs.io/)
- [gojimmypi.github.io/Hazard3-Doom](https://gojimmypi.github.io/Hazard3-Doom/) web device tool
- [ambitious TO-DO list](https://github.com/gojimmypi/Hazard3-Doom/blob/develop/TODO.md)

## Hardware

Can run on most FPGA boards, currently implemented on:

- [ulx3s](https://radiona.org/ulx3s/) buy at [Mouser](https://www.mouser.com/c/?q=ulx3s)
- [ulx4m-ls](https://intergalaktik.eu/projects/ulx4m-ls), sign up at [Crowd Supply](https://www.crowdsupply.com/intergalaktik/ulx4m)
- [ulx5m-gs](https://github.com/intergalaktik/ulx5m-gs), reach out on Discord or send me a message if interested.

## Lattice

Maker of the ECP5 FPGA used in the ULX3S and ULX4M boards:

- [ECP5 / ECP5-5G Product](https://www.latticesemi.com/en/Products/FPGAandCPLD/ECP5)

For reference, this DDR3 controller NOT used in Hazard3 Doom, but is a good example of a Lattice IP core:

- [DDR3 SDRAM Controller General Purpose DDR3 Memory Interface Controller](https://www.latticesemi.com/en/products/designsoftwareandip/intellectualproperty/ipcore/ipcores01/ddr3sdramcontroller) 

## Alliance Memory 

The DDR3 memory on the ULX4M:

- [AS4C256M16D3 DDR3](https://www.alliancememory.com/wp-content/uploads/AllianceMemory_4G_DDR3_AS4C256M16D3C_May2020_Rev1.1_Final.pdf)

## LiteX

Code generator, used for DDR3 controller for Hazard3-Doom.

- [enjoy-digital/litedram](https://github.com/enjoy-digital/litedram) - The DDR3 controller used in Hazard3 Doom.
- [LiteX BIOS](https://github.com/enjoy-digital/litex/tree/master/litex/soc/software/bios)
- [BrunoLevy/learn-fpga/litex-boards](https://github.com/BrunoLevy/learn-fpga/blob/master/LiteX/litex-boards.md) Learn more about LiteX.
- [MicroPython on LiteX: Python at both ends](https://enjoy-digital.github.io/posts/micropython-on-litex/)

## wolfSSL

Cryptographic libraries. I wrote some related ESP32 and RISC-V blogs while working at wolfSSL:

- [wolfSSL visits Radiona in Zagreb](https://www.wolfssl.com/wolfssl-visits-radiona-in-zagreb/)
- [wolfSSL on Softcore RISC-V](https://www.wolfssl.com/wolfssl-softcore-risc-v/) Hazard3 on the ULX3S!
- [Part 1: Ready for Integration: wolfSSL and RISC-V](https://www.wolfssl.com/part-1-ready-for-integration-wolfssl-and-risc-v/)
- [Part 2: Installing and Configuring wolfSSL on RISC-V](https://www.wolfssl.com/part-2-installing-and-configuring-wolfssl-on-risc-v/)
- [Part 3: Sample Application: Integrating wolfSSL with a RISC-V](https://www.wolfssl.com/part-3-sample-application-integrating-wolfssl-with-a-risc-v/)
- [Part 4: Customization and Advanced wolfSSL Features on RISC-V](https://www.wolfssl.com/part-4-customization-and-advanced-wolfssl-features-on-risc-v/)
- [Part 5: 5 Real-World Use Cases and Troubleshooting ](https://www.wolfssl.com/part-5-5-real-world-use-cases-and-troubleshooting/)
- [Secure Your Apple HomeKit Espressif ESP32 Devices with wolfSSL](https://www.wolfssl.com/secure-your-apple-homekit-espressif-esp32-devices-with-wolfssl/) (connect your ULX3S ESP32)

## wolfSSL Examples

Some things to do with the ESP32 on the ULX3S:

My [SSH on a stick](https://x.com/gojimmypi/status/1516584157228326919?a=A5C2RTqSY7KkGzaPOYY&s=20) (the M5Stack ESP32 "Stick"):

- [SSH to UART for the ESP32](https://github.com/wolfSSL/wolfssh-examples/tree/main/Espressif/ESP32/ESP32-SSH-Server)
- [SSH to UART for the ESP8266](https://github.com/wolfSSL/wolfssh-examples/tree/main/Espressif/ESP8266/ESP8266-SSH-Server)

More wolfSSL Links:

- [wolfBoot secure bootloader](https://github.com/wolfSSL/wolfboot)
- [What wolfSSL supports for RISC-V Users](https://www.wolfssl.com/what-wolfssl-supports-for-risc-v-users/)
- [Debugging](https://www.wolfssl.com/documentation/manuals/wolfssl/chapter08.html)

## Waveshare

Some of the many available RPi Carriers for ULX4M and ULX5M boards:

- [CM4-IO-BASE-A](https://www.waveshare.com/wiki/CM4-IO-BASE-A)
- [CM5-IO-BASE-B Mini Base Board (B)](https://www.waveshare.com/wiki/CM5-IO-BASE-B), [product page](https://www.waveshare.com/CM5-IO-BASE-B.htm)
- [CM5-IO-BASE-B Schematic](https://files.waveshare.com/wiki/CM5-IO-BASE-B/CM5-IO-BASE-B-Sch.pdf)

## Other Cool Stuff

- [Soft z80386 on the ULX3S](https://github.com/gojimmypi/z80386-ulx3s-doom) (using [nand2mario z386 MiSTer core](https://github.com/nand2mario/z486_MiSTer/tree/5a11fe819661d661732d3e5c0725807b65584319)).
- [nand2mario's Intel 8086 Microcode Explorer](https://nand2mario.github.io/8086_microcode.html)
- [Bruno Levy's HDMI Tutorial](https://github.com/BrunoLevy/learn-fpga/blob/master/FemtoRV/TUTORIALS/HDMI.md)
- [ulx3s.github.io](https://ulx3s.github.io/) for examples and more
- [CoreMark](https://github.com/eembc/coremark)
- [pinout](https://pinout.readthedocs.io/en/latest/)
- [fpgas.online](https://fpgas.online/)
- [DOOM on Bare-Metal FPGA by mummanajagadeesh](https://mummanajagadeesh.github.io/blogs/doom-on-de0-nano-fpga/)
- [YosysHQ/nerv](https://github.com/YosysHQ/nerv) - Naive Educational RISC-V Processor

## Supercon 2019 Badge

Also used a Lattice ECP5 FPGA, a great example of a custom badge with a lot of features:

- [Jeroen Domburg - Design and Manufacture of the Hackaday Superconference Badge - YouTube](https://www.youtube.com/watch?v=X39nnPWmkvA)
- [Behind the Scenes of the 2019 Superconference Badge - Hackaday](https://hackaday.com/2019/11/16/behind-the-scenes-of-the-2019-superconference-badge/)
- [2019 Superconference Badge Gold Release Bitstreams](https://github.com/Spritetm/hadbadge2019_fpgasoc/releases/tag/1.0)
- [2019 Superconference Badge PCB Files](https://github.com/Spritetm/hadbadge2019_pcb)
- [2019 Superconference Badge Gold image](https://github.com/Spritetm/hadbadge2019_fpgasoc/releases/tag/1.0)
- 
## GateMate

The FPGA on the [ULX5M](https://github.com/intergalaktik/ulx5m-gs):

- [GateMate FPGA Datasheet CCGM1A1 CCGM1A2](https://colognechip.com/docs/ds1001-gatemate1-datasheet-latest.pdf)
- [A 3.3V GPIO Tolerance Evaluation for GateMate FPGA](https://github.com/pu-cc/gm_gpio_ringosc)
- [oshn.eu/gatemate](https://oshn.eu/gatemate)

## Bootloaders

- [tinydfu-bootloader for the ULX5M](https://github.com/pu-cc/tinydfu-bootloader/tree/master)
- [emard's ULX3S DFU Binaries](https://github.com/emard/ulx3s-bin/tree/master/fpga/dfu)
- [emard's Hackaday Supercon 2019 Playground](https://github.com/emard/had2019-playground/tree/master/projects/bootloader)
- [Hazard3-Doom DFU bootloader for ULX3S](https://github.com/ulx3s/Hazard3-Doom/tree/main/bootloader)

## Toolchain

- [verilator](https://verilator.org/guide/latest/install.html)
- [YosysHQ/oss-cad-suite-build](https://github.com/YosysHQ/oss-cad-suite-build)
- [YosysHQ ECP5 Primitives](https://github.com/YosysHQ/nextpnr/blob/main/ecp5/docs/primitives.md)
- [usbview](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/usbview)
- [github.com/olofk/serv](https://github.com/olofk/serv) Award Winning SERV RISC-V!
- [my VLE - Verilog Language Extension for Visual Studio](https://marketplace.visualstudio.com/items?itemName=gojimmypi.gojimmypi-verilog-language-extension)

## Tigard JTAG 

- [Crowd Supply Tigard](https://www.crowdsupply.com/securinghw/tigard), and YouTube video [Tigard: An open source FT2232H-based, multi-protocol, multi-voltage](https://www.youtube.com/watch?v=pF18srvJook)
- [Tigard on Mouser](https://www.mouser.com/en/c/?q=TIGARD)
- [github.com/tigard-tools/tigard](https://github.com/tigard-tools/tigard)
- [1bitsquared.com/tigard](https://1bitsquared.com/products/tigard)
- [learn.securinghardware.com](https://learn.securinghardware.com/)
- [Circuit Python](https://circuitpython.org/blinka/securinghw_tigard/)
- [VoidStar Security Wiki](https://voidstarsec.com/hw-hacking-lab/jtag-swd) JTAG / Debug Adapters

## Tiny Tapeout

I was also a workshop assistant for the Tiny Tapeout workshop at Supercon 2026. Links for more information:

- [Tiny Tapeout](https://tinytapeout.com/)
- [Tiny Tapeout Store](https://store.tinytapeout.com/)
- [Your projects on Tiny Tapeout App](https://app.tinytapeout.com/)
- [Tiny Tapeout Advanced Template Project](https://wokwi.com/projects/419323243133324289) (includes bidirectional pins)
- [Tiny Tapeout GDS Action for the ULX3S and ULX4M ECP5 FPGA](https://github.com/marketplace/actions/tiny-tapeout-gds-action-for-the-ulx3s-and-ulx4m-ecp5-fpga)
- [TT fpga-ulx3s-experimental-test](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/actions/runs/38768965517/workflow)
- [TT Commander](https://commander.tinytapeout.com/) connect to your TT board!

## Hazard3 Doom Credits and Licensing

No paid affiliate or sponsored links: everything mentioned is just from my personal experience. 
No particular endorsement is implied. I have no financial interest in any of the products or companies mentioned.

For Hazard3 Doom:

- [ATTRIBUTION](https://github.com/ulx3s/Hazard3-Doom/blob/main/ATTRIBUTION.md)
- [LICENSING](https://github.com/ulx3s/Hazard3-Doom/blob/main/LICENSING.md) and [LICENSES](https://github.com/ulx3s/Hazard3-Doom/tree/main/LICENSES)

## Chat and support

Discord Channel

  - [https://discord.gg/qwMUk6W](https://discord.gg/qwMUk6W) (problems/question/general chat)

Gitter Channel

  - [https://gitter.im/ulx3s/Lobby](https://gitter.im/ulx3s/Lobby) (Focused on development)

## Contact

[Contact me](https://gojimmypi.github.io/contact/) for corrections, additions or comments.
