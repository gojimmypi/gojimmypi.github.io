---
layout: post
title: "Hazard3 RISC-V Doom with HDMI on the ULX3S"
date: '2026-07-11'
author: gojimmypi
description: "Initial command notes for programming the Hazard3 SoC on the ULX3S and starting RISC-V OpenOCD."
tags:
- Hazard3
- RISC-V
- Doom
- ULX3S
- FPGA
- HDMI
- OpenOCD
- Radiona
- WIP
---


```
cd /mnt/c/workspace/

cd Hazard3/example_soc/synth
make -f ULX3S.mk prog

cd /mnt/c/workspace/Hazard3/example_soc

riscv-openocd -f ulx3s-openocd.cfg
```