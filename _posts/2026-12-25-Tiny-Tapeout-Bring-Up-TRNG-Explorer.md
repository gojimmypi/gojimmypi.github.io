---
layout: post
title: "Tiny Tapeout Bring-Up TRNG Exploerer GF26a"
date: '2026-12-25'
author: gojimmypi
description: "Some notes on Tiny Tapeout Bring-Up TRNG Explorer GF26a"
tags:
- UART
- FSM
- Finite State Machine
- TinyTapeout
- TRNG
- WIP
---

Near the end of December, I received my first ever TT board from the Tiny Tapeout GF26a shuttle that I submitted back in June!  

TL;DR: The good news is the Ring Oscillators are all working! The yet-to-be-determined news is whether the TRNG (True Random Number Generator) is working robustly. 

Initially it seems there may be about 40% / 60% bias for zeros vs ones. There are many variables, and this is via the simplest and slowest UART interface.

Included on the chip are some textbook "whiteners", such as the [Galois LFSR Stream Conditioning](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/blob/8fb190d818c6876f2a937cd69aae7701b30aa5da/src/TRNG/trng_lab_core.v#L333)
option enabled in [project_config.v](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/blob/8fb190d818c6876f2a937cd69aae7701b30aa5da/src/project_config.v#L157) with `TRNG_CONDITIONED_STREAM_GALOIS`.

Still super cool to have it working, as without the oscillators ringing, the project would have been rather boring. 
At the [core](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/blob/main/src/TRNG/trng_lab_core.v) is this Global Foundries specific code that was never tested before manufacture (no stress, haha!):

```verilog
    (* keep_hierarchy, keep, dont_touch *) gf180mcu_fd_sc_mcu7t5v0__inv_2 u_inv
    (
        .I(a),
        .ZN(y)
    );
```

... and then assembled into a ring oscillator. The "Keep, don't touch" is a hint that "_yes, the code looks wonky, but leave it just like this_".

```verilog
module trng_ro
#(
    parameter integer STAGES = 3
)
(
    input  wire enable,
    output wire ro_out
);

/* We need at least 3 stages, hard stop otherwise */
generate
    if ((STAGES < 3) || ((STAGES % 2) == 0)) begin : gen_bad_ro_stage_count
        TRNG_RO_STAGE_COUNT_MUST_BE_ODD_AND_AT_LEAST_3 u_stop ();
    end
endgenerate

    (* keep, dont_touch *) wire [STAGES-1:0] inv_in;
    (* keep, dont_touch *) wire [STAGES-1:0] inv_out;

    assign inv_in[STAGES-1:1] = inv_out[STAGES-2:0];
    assign inv_in[0] = inv_out[STAGES-1] & enable;

    /* connect output to last stage of the inverter sequence */
    assign ro_out = inv_out[STAGES-1];

    /* inv_array is an array of inverter cell instances forming one ring */
    (* keep_hierarchy, keep, dont_touch *) trng_ro_inverter_cell inv_array [STAGES-1:0]
    (
        .a(inv_in),
        .y(inv_out)
    );

endmodule /* trng_ro */
```

## Project Summary

Details of this project are located in [docs/info.md](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/blob/main/docs/info.md) on GitHub.

This project is part of [Tiny Tapeout GF 26a](https://app.tinytapeout.com/shuttles/ttgf26a) shuttle in [Project #4337](https://app.tinytapeout.com/projects/4337).

Originally, I had started this project for the TTSKY shuttle, [here](https://github.com/gojimmypi/ttsky-UART-FSM-TRNG-Lab), but ran out of time for submission. 

I had been working on a TRNG (True Random Number Generator) originally designed and tested on for the ULX3S FPGA board. See [ttgf-UART-FSM-TRNG-Lab/ulx3s](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/tree/main/ulx3s)

## Tools Used

- Visual Studio 2026 with my [Verilog Language Extension](https://marketplace.visualstudio.com/items?itemName=gojimmypi.gojimmypi-verilog-language-extension). (Windows 11 / WSL)
- [YosysHQ oss-cad-suite-build](https://github.com/yosyshq/oss-cad-suite-build) Open source "RTL synthesis, formal hardware verification, place & route, FPGA programming, and testing with support for HDLs like Verilog, Migen, and Amaranth"
- [TinyTapeout/ttgf-verilog-template](https://github.com/TinyTapeout/ttgf-verilog-template) GDS template.
- The ULX3S action that I published to the GitHub marketplace: [Tiny Tapeout GDS Action for the ULX3S and ULX4M ECP5 FPGA](https://github.com/marketplace/actions/tiny-tapeout-gds-action-for-the-ulx3s-and-ulx4m-ecp5-fpga).

## Initial Bring-Up

The quickest way to test a Tiny Tapout board is the webUSB Commander App at [commander.tinytapeout.com](https://commander.tinytapeout.com/)

![Tiny Tapeout Commander connection dialog](../tinytapeout/images/Tiny-Tapeout-Commander-Connect.png) 

This project is number `352` and called "Hardware Entropy Explorer: UART/SPI TRNG and PUF":

![Tiny Tapeout Commander config](../tinytapeout/images/Tiny-Tapeout-Commander-Config.png)

You can interact with the board:

![Tiny Tapeout Commander interaction](../tinytapeout/images/Tiny-Tapeout-Commander-Interact.png)

And enter Python `REPL` commands directly in the browser:

![Tiny Tapeout Commander REPL](../tinytapeout/images/Tiny-Tapeout-Commander-REPL.png)

The important thing is that the clock is set to 25MHz (GDS build time warns of timing problems at higher frequencies), ymmv. 

```python
tt.shuttle.tt_um_gojimmypi_ttgf_UART_FSM_TRNG_Lab.enable()
tt.clock_project_PWM(25000000)
tt.reset_project(True)
tt.reset_project(False)
```

The UART is set to 115200 baud, 8 bits, no parity, 1 stop bit. The TX/RX pins are `20` and `37` respectively.

If *not* using an external TTY USB adapter, this is the code to use in the Python REPL:

```python
from machine import UART, Pin
from time import sleep_ms
uart = UART(1, baudrate=115200, bits=8, parity=None, stop=1, tx=Pin(20), rx=Pin(37), timeout=1000, rxbuf=4096)
print(uart)
```

Expect an output like:

```text
UART(1, baudrate=115200, bits=8, parity=None, stop=1, tx=20, rx=37, txbuf=256, rxbuf=4096, timeout=1000, timeout_char=1, invert=None, irq=0)
```

Test it by sending a `V` AND carriage return command to get the version string:

```python
uart.read()
uart.write(b'V\r')
sleep_ms(100)
print(repr(uart.read()))
```

The version in the silicon is:

```text
b'Version 1.0.5 6/21/2026\r'
```


## Entropy Explorer UART Commands

To talk to the registers, there are single-character commands:

## UART TRNG Command Interface

All commands are ASCII and terminated with `\r`.  
Responses are ASCII for normal register/configuration commands, typically:

`` R<n>=<value> ``

The optional `Bxx` raw stream command returns binary bytes and does not append `OK<CR>`.

---

### Write Commands

| Command  | Description |
|----------|-------------|
| `E<n>`   | Write enable bit (0=disable, 1=enable) |
| `S<n>`   | Write source select |
| `V<n>`   | Write control bit 1 |
| `W<n>`   | Write control bit 2 |
| `D<hex>` | Write divider |
| `M<hex>` | Write mode |
| `O<hex>` | Write oscillator enable mask |

**Special:**
- `V\r` -> returns version string (if enabled in build)

---

### Read Commands

| Cmd | Description |
|-----|-------------|
| R0 | Read reg_ctrl |
| R1 | Read reg_src |
| R2 | Read reg_div |
| R3 | Read reg_mode |
| R4 | Read reg_oscen |
| R5 | Read reg_status |
| R6 | Read reg_rawlo |
| R7 | Read reg_rawhi |

---

See the [UART TRNG Command Interface](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/blob/main/docs/info.md#uart-trng-command-interface)

A useful helper is this Python function to send a command and read the response:

```python
def cmd(s):
    uart.write(s + "\r")
    sleep_ms(100)
    print(uart.read())

```

Then the version command used aboveis simply:

```
cmd('V')
```

Sample random bytes from the TRNG via UART:

```python
# Disable periodic sampling
cmd("E0")

# Select XOR ring oscillator source
cmd("S2")

# Enable only RO0, the 7-stage oscillator
cmd("O01")

# Set sampling divider to 0x10
cmd("D10")

# Enable periodic sampling
cmd("E1")

# Read 16 raw binary random bytes
cmd("B10")

# Read 16 more raw binary random bytes
cmd("B10")

```

Output should look something like this:

```text
>>> # Disable periodic sampling
>>> cmd("E0")
b'OK\r'
>>> # Select XOR ring oscillator source
>>> cmd("S2")
b'OK\r'
>>> # Enable only RO0, the 7-stage oscillator
>>> cmd("O01")
b'OK\r'
>>> # Set sampling divider to 0x10
>>> cmd("D10")
b'OK\r'
>>> # Enable periodic sampling
>>> cmd("E1")
b'OK\r'
>>> # Read 16 raw binary bytes
>>> cmd("B10")
b'\x86\x03\x18\x0c$4\x0c\x0b\xc0\xd00\r\x9000`'
>>> # Read 16 raw binary bytes
>>> cmd("B10")
b'a\xc0\x84C$C\xb0\xc2\t$\xc20\x0cC\x0cH'
>>> # Read 16 raw binary bytes
>>> cmd("B10")
b'a\x90\x860\x0c\x0c\xc3\x0c\xc3\xc00$C0$\x86'
>>> # Read 16 raw binary bytes
>>> cmd("B10")
b'\r\x12\x0b\x86\x90\xd0\x0c$CC0\x0c\x86\xc2\xd0\x03'
>>> 
```

A little more pretty output can use this improved `cmd` function:

```python
def cmd(s):
    uart.write(s + "\r")
    sleep_ms(100)
    data = uart.read()
    if s.startswith("B"):
        # Raw binary
        print(" ".join("{:08b}".format(b) for b in data))
    elif s.startswith("C"):
        # Conditioned, in hex
        print(" ".join("%02X" % b for b in data))
    else:
        print(data.decode().strip())

```

Next, is the bottomless rabbit hole of entropy exploration and analysis, such as:

[usnistgov/SP800-90B_EntropyAssessment](https://github.com/usnistgov/SP800-90B_EntropyAssessment)


## Resources, Inspiration, Credits, and Other Links

- [Getting started with the Tiny Tapeout 04+ demo board](https://tinytapeout.com/guides/get-started-demoboard/)
- [TT MicroPython SDK v3](https://github.com/TinyTapeout/tt-micropython-firmware)
- [TT Commander App](https://github.com/TinyTapeout/tt-commander-app)
- [Commander Python control implementation](https://github.com/TinyTapeout/tt-commander-app/blob/main/src/ttcontrol/ttcontrol.py)
