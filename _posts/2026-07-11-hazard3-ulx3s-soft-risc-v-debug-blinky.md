---
layout: post
title: "Debugging Hazard3 RISC-V Blinky on the ULX3S"
description: "Building and programming the Hazard3 SoC on the ULX3S, debugging blinky with OpenOCD and GDB, and uploading Doom and WAD files."
date: '2026-07-11'
author: gojimmypi
tags:
- RISC-V
- Hazard3
- Toolchain
- GCC
- GDB
- OpenOCD
- Bare Metal
- Embedded Systems
- FPGA
- WSL
- ULX3S
- JTAG
- Doom
- WIP
---


After toolchains installed, open several DOS and WSL Prompts to single-step debug the blinky example.

The basic steps are:

- Build and flash the SoC FPGA bitstream
- Run OpenOCD listener
- Run gdb to load and run the initial firmware
- TRun the Doom load to send 

It can be handy to have some steps in separate bash / DOS / PowerShell command line sessions:

![doom-dev-windows.jpg](../images/doom-dev-windows.jpg)


## Build and flash RISC-V SoC

The ULX3S needs the FTDI drivers when using `fujprog-v48-win64.exe` on Windows for this step. Use Windows Device Manager if needed:

![zadig-change-to-ftdi](../images/ulx3s-zadig-change-to-ftdi.jpg)


An `soc` bash prompt for loading the GPFA bitstream file:

```bash
cd /mnt/c/workspace/

cd Hazard3/example_soc/synth

# Hard clean
rm -f fpga_ulx3s.json fpga_ulx3s.config fpga_ulx3s.bit fpga_ulx3s.svf
rm -f synth.log pnr.log

# Build
make -B -f ULX3S.mk bit

# Flash
./fujprog-v48-win64.exe fpga_ulx3s.bit
```

There's also a bash script to build and flash. It can take a considerable amount of time to build (synthesize) the bitstream file.

```
 ./build_flash.sh
```

Expected output:

```text
[ ... snip ... ]
>>> Generate Bitstream

ecppack --compress --svf fpga_ulx3s.svf --idcode 0x41113043 fpga_ulx3s.config fpga_ulx3s.bit
gojimmypi:/mnt/c/workspace/Hazard3/example_soc/synth
$ ./fujprog-v48-win64.exe fpga_ulx3s.bit
ULX2S / ULX3S JTAG programmer v4.8 (git 96ebb45 built Oct  7 2020 22:42:00)
Copyright (C) Marko Zec, EMARD, gojimmypi, kost and contributors
Using USB cable: ULX3S FPGA 12K v3.0.3
Programming: 100%
Completed in 23.89 seconds.
```

See the generated `pnr.log` and `synth.log` files for more details.

## Build C example

A `fw` named bash prompt:

```bash
cd /mnt/c/workspace/hazard3/example_soc/synth/hazard3-fw

 ./build.sh
```

Expected output:

```text
/opt/riscv/lib/gcc/riscv32-unknown-elf/12.2.0/../../../../riscv32-unknown-elf/bin/ld: warning: hazard3-test.elf has a LOAD segment with RWX permissions
```

## Driver Change

Note that using the FPGA flash tool `fujprog` requires FTDI drivers on Windows; In contrast using the UART, OpenOCD, GDB, requires `lisusbK` drivers.

Use Zadig to change to `libusbK`, Use the Windows Device Manager to change to `FTDI` (the Windows default).

If Windows prompts to resstart, that is typically not needed. Simply unplug the USB devices, wait 30 seconds, and try again.

## Run OpenOCD

OpenOCD requires `libusbK` drivers when using `fujprog-v48-win64.exe` on Windows for this step.

Stop OpenOCD when changing drivers.

A DOS prompt named `OpenOCD`:

```dos
C:\workspace\hazard3\example_soc

C:\SysGCC\esp32-master\tools\openocd-esp32\v0.12.0-esp32-20240318\openocd-esp32\bin\openocd -d2 -f ulx3s-openocd.cfg
```

Expected output:

```text
Open On-Chip Debugger v0.12.0-esp32-20240318 (2024-03-18-18:26)
Licensed under GNU GPL v2
For bug reports, read
        http://openocd.org/doc/doxygen/bugs.html
debug_level: 2
Info : only one transport option; autoselecting 'jtag'
Info : clock speed 1000 kHz
Info : JTAG tap: lfe5u85.hazard3 tap/device found: 0x41113043 (mfg: 0x021 (Lattice Semi.), part: 0x1113, ver: 0x4)
Info : [lfe5u85.hazard3] datacount=1 progbufsize=2
Info : [lfe5u85.hazard3] Disabling abstract command reads from CSRs.
Info : [lfe5u85.hazard3] Disabling abstract command writes to CSRs.
Info : [lfe5u85.hazard3] Examined RISC-V core; found 1 harts
Info : [lfe5u85.hazard3]  XLEN=32, misa=0x40801101
Info : [lfe5u85.hazard3] Examination succeed
Info : starting gdb server for lfe5u85.hazard3 on 3333
Info : Listening on port 3333 for gdb connections
Info : Listening on port 6666 for tcl connections
Info : Listening on port 4444 for telnet connections
```

or in WSL/Linux:

```bash
cd /mnt/c/workspace/Hazard3/example_soc

riscv-openocd -f ulx3s-openocd.cfg
```

## GDB

GDB requires `libusbK` drivers when using `fujprog-v48-win64.exe` on Windows for this step.

To change from `FTDI` to `libusbK`, use Zadig:

![ulx3s-zadig-change-to-libusbk](../images/ulx3s-zadig-change-to-libusbk.jpg)

Stop gdb server debugging instance when changing drivers.

This can be _either_ Visual Studio with VisualGDB, or a WSL prompt (not both!)

```
/opt/riscv/bin/riscv32-unknown-elf-gdb hazard3-test.elf
```

## Doom and WADs

Another PowerShell prompt named `WAD`:

This step requires an external USB-TTY adapter connected to 

- RxD (yellow wire) on the external UART is connected to J1 Pin 8 (GP1). `J1 1+` 
- TxD (orange wire) on the external UART is connected to J1 Pin 6 (GP0). `J1 0+` (immediately next to ground)


Load the Doom executable with `.\doom\upload-doom-image.py`:

```
py .\doom\upload-doom-image.py `
     .\doom\build-doom-image\hazard3-doom.h3d `
     --port COM7
```

Expected output:

```
Opening COM7 at 115200; payload=542384, CRC32=0xe5fb3350

H3L READY
  load=0x20100000 bytes=0x000846B0 entry=0x20100000
  bss=0x201846B0 bss_bytes=0x0003B870 crc32=0xE5FB3350
H3L DATA
Uploading payload: 542384/542384 (100.0%)
H3L OK elapsed_ms=0x0000B8A6
> Upload accepted in 47.3 seconds
```

Load the Doom WAD file _after_ loading the Doom executable:

```
py .\doom\upload-wad.py `
     .\doom1.wad `
     --port COM7 `
     --launch
```

Expected output:

```text

```