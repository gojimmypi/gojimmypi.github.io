---
layout: post
title: "Installing Hazard3 RISC-V OpenOCD"
description: "Installing and configuring RISC-V OpenOCD for Hazard3, with FTDI adapter support on Windows and WSL."
date: '2026-07-10'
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
- WIP
---


Ensure OpenOCD is installed and has FTDI ft232r support as well as RISC-V aware

```
openocd --version

openocd -c "adapter list; shutdown" 2>&1 | grep -E 'ft232r|Adapter'
openocd -c "target types; shutdown" 2>&1 | grep riscv
```

To install, see:

- [github.com/sysprogs/openocd](https://github.com/sysprogs/openocd)
- [gnutoolchains.com/arm-eabi/openocd](https://gnutoolchains.com/arm-eabi/openocd/)


Ensure the ULX3S is connected!

If the OpenOCD is too old, or not built with proper options, an error will occur.

```text
$ sudo openocd -d2 -f ulx3s-openocd.cfg
Open On-Chip Debugger 0.11.0
Licensed under GNU GPL v2
For bug reports, read
        http://openocd.org/doc/doxygen/bugs.html
debug_level: 2

Info : only one transport option; autoselect 'jtag'
Error: ft232r not found: vid=0403, pid=6015, serial=[any]
```

Nearly any OpenOCD can probably be used. Here using the VisualGDB Sysprogs SysGCC one:

```powershell
cd C:\workspace\hazard3\example_soc

C:\SysGCC\esp32-master\tools\openocd-esp32\v0.12.0-esp32-20240318\openocd-esp32\bin\openocd -d2 -f ulx3s-openocd.cfg
```

Output looks like this:


```text
C:\workspace\hazard3\example_soc> C:\SysGCC\esp32-master\tools\openocd-esp32\v0.12.0-esp32-20240318\openocd-esp32\bin\openocd -d2 -f ulx3s-openocd.cfg
Open On-Chip Debugger v0.12.0-esp32-20240318 (2024-03-18-18:26)
Licensed under GNU GPL v2
For bug reports, read
        http://openocd.org/doc/doxygen/bugs.html
debug_level: 2
Info : only one transport option; autoselecting 'jtag'
DEPRECATED! use 'ft232r vid_pid' not 'ft232r_vid_pid'
DEPRECATED! use 'ft232r tck_num' not 'ft232r_tck_num'
DEPRECATED! use 'ft232r tms_num' not 'ft232r_tms_num'
DEPRECATED! use 'ft232r tdi_num' not 'ft232r_tdi_num'
DEPRECATED! use 'ft232r tdo_num' not 'ft232r_tdo_num'
DEPRECATED! use 'ft232r trst_num' not 'ft232r_trst_num'
DEPRECATED! use 'ft232r srst_num' not 'ft232r_srst_num'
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

Note if OpenOCD _still_ does not connect, for Windows check the USB Drivers:

![ulx3s-zadig-change-to-libusbk.jpg](../images/ulx3s-zadig-change-to-libusbk.jpg)

If `libusbK` driver is _not_ installed, expect an error like this:

```text
C:\workspace\hazard3\example_soc>C:\SysGCC\esp32-master\tools\openocd-esp32\v0.12.0-esp32-20240318\openocd-esp32\bin\openocd -d2 -f ulx3s-openocd.cfg
Open On-Chip Debugger v0.12.0-esp32-20240318 (2024-03-18-18:26)
Licensed under GNU GPL v2
For bug reports, read
        http://openocd.org/doc/doxygen/bugs.html
debug_level: 2
Info : only one transport option; autoselecting 'jtag'
DEPRECATED! use 'ft232r vid_pid' not 'ft232r_vid_pid'
DEPRECATED! use 'ft232r tck_num' not 'ft232r_tck_num'
DEPRECATED! use 'ft232r tms_num' not 'ft232r_tms_num'
DEPRECATED! use 'ft232r tdi_num' not 'ft232r_tdi_num'
DEPRECATED! use 'ft232r tdo_num' not 'ft232r_tdo_num'
DEPRECATED! use 'ft232r trst_num' not 'ft232r_trst_num'
DEPRECATED! use 'ft232r srst_num' not 'ft232r_srst_num'
Error: libusb_open() failed with LIBUSB_ERROR_NOT_SUPPORTED
Error: ft232r not found: vid=0403, pid=6015, serial=[any]


Error: [lfe5u85.hazard3] Unsupported DTM version: -1
Error: [lfe5u85.hazard3] Could not identify target type.
```

When changing drivers the UDB cable may need to be disconnected (wait 30 seconds) and reconnected to ensure Windows properly uses the correct driver.
