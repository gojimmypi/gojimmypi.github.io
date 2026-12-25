---
layout: post
title: "Installing and Using GDB for Hazard3 RISC-V"
date: '2026-07-12'
author: gojimmypi
description: "Checking the RISC-V GDB version and connecting to OpenOCD to load, halt, and debug Hazard3 firmware."
tags:
- RISC-V
- Hazard3
- GDB
- OpenOCD
- Toolchain
- Bare Metal
- Embedded Systems
- FPGA
- WSL
- WIP
---


```
$ /opt/riscv/bin/riscv32-unknown-elf-gdb --version
GNU gdb (GDB) 12.1
Copyright (C) 2022 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
```

```
cd /mnt/c/workspace/Hazard3/example_soc/synth/hazard3-fw

/opt/riscv/bin/riscv32-unknown-elf-gdb hazard3-test.elf
```

At the gdb prompt (one line at a time)

```
target extended-remote localhost:3333
monitor halt
load
set $pc = _start
break main
continue
```