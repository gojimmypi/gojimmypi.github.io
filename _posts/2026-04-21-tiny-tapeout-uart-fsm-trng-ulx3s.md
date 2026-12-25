---
layout: post
title: "ULX3S Tiny Tapeout UART FSM TRNG Lab"
date: '2026-04-21'
author: gojimmypi
description: "UART (Universal Asynchronous Receiver/Transmitter) FSM (Finite State Machine) for the ULX3S FPGA board and Tiny Tapeout to explore TRNG"
tags:
- UART
- ULX3S
- FPGA
- FSM
- Finite State Machine
- Radiona
- TinyTapeout
- TRNG
- WIP
---

In this post, we will explore the implementation of a UART (Universal Asynchronous Receiver/Transmitter) FSM (Finite State Machine) for the ULX3S FPGA board. This design is part of the Tiny Tapeout project, which aims to create small, open-source hardware designs.

Projects are at: https://app.tinytapeout.com/projects

My GF26 is at https://app.tinytapeout.com/projects/4337/ with published [Tiny Tapeout GF 26a Datasheet](https://tinytapeout.github.io/tinytapeout-gf-26a/datasheet.pdf)

My SKY26a is at https://app.tinytapeout.com/projects/4338/

Calculator: https://app.tinytapeout.com/calculator?tiles=1&pcbs=1&shuttle=chipfoundry


Visit https://github.com/TinyTapeout/ttsky-analog-template and click "Use this template" to create your own repository based on the ttsky-analog-template. This template provides a starting point for your project, including the necessary files and structure to get you up and running quickly.

This operation creates an [initial commit](https://github.com/gojimmypi/ttsky-UART-FSM-TRNG-Lab/commit/2d106018fddfb30a39a53792ee10241eb013eead) with template files.

https://github.com/new?template_name=ttsky-analog-template&template_owner=TinyTapeout

The repo name used here is `ttsky-UART-FSM-TRNG-Lab`.

```bash
git clone https://github.com/gojimmypi/ttsky-UART-FSM-TRNG-Lab.git
```

Set [initial defaults](https://github.com/gojimmypi/ttsky-UART-FSM-TRNG-Lab/commit/cf8bcf2b047d600b1f728066ba153d82862bda16) and [apply changes](https://github.com/gojimmypi/ttsky-UART-FSM-TRNG-Lab/commit/34b2245f471a4b915bfabbc93fe16ad6149dd9ac) to appease CI complaints such as these:

```text
## Errors in info.yaml
- Please fill in the 'pinout' section

## Errors in docs/info.md
- Missing 'How it works' section in docs/info.md
- Missing 'How to test' section in docs/info.md
```

The initial `docs/info.md`:

(yes, the CI will fail if this file is not edited from default text)

```markdown
<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

Currently does nothing, just to pass CI

## How to test

Commit changes

## External hardware

So far, none.
```

The initial `src/project.v`:

```verilog
/*
 * Copyright (c) 2026 gojimmypi
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_gojimmypi (
    input  wire       VGND,
    input  wire       VDPWR,    // 1.8v power supply
//  input  wire       VAPWR,    // 3.3v power supply
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
//    inout  wire [7:0] ua,       // Analog pins, only ua[5:0] can be used
    input  wire       ena,      // always 1 when the design is powered
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

    wire unused_ok;

    assign unused_ok = &{VGND, VDPWR, ena, clk, rst_n, uio_in, ua};

    assign uo_out  = rst_n ? ui_in : 8'h00;
    assign uio_out = 8'h00;
    assign uio_oe  = 8'h00;

endmodule

`default_nettype wire
```

The initial `info.yml`:

```yaml
# Tiny Tapeout project information
project:
  title:        "UART FSM TRNG PUF Explorer"      # Project title
  author:       "gojimmypi"      # Your name
  discord:      "gojimmypi"      # Your discord username, for communication and automatically assigning you a Tapeout role (optional)
  description:  "Universal Asynchronous Receiver/Transmitter Finite State Machine for Exploring ASIC Hardware Physically Unclonable Function True Random Number Generators"      # One line description of what your project does
  language:     "Analog" # other examples include Verilog, Amaranth, VHDL, etc
  clock_hz:     25000000       # Clock frequency in Hz (or 0 if not applicable)

  # How many tiles your design occupies? A single tile is about 167x108 uM.
  tiles: "1x2"          # Valid values for analog projects: 1x2, 2x2

  # How many analog pins does your project use?
  analog_pins: 0        # Valid values: 0 to 6
  uses_3v3: false       # Set to true if your project uses 3.3V (VAPWR) in addition to 1.8V (VDPWR)

  # Your top module name must start with "tt_um_". Make it unique by including your github username:
  top_module:  "tt_um_gojimmypi"

  # List your project's source files here. Source files must be in ./src and you must list each source file separately, one per line:
  source_files:
    - "project.v"

# The pinout of your project. Leave unused pins blank. DO NOT delete or add any pins.
# This section is for the datasheet/website. Use descriptive names (e.g., RX, TX, MOSI, SCL, SEG_A, etc.).
pinout:
  # Inputs
  ui[0]: "inputa"
  ui[1]: "inputb"
  ui[2]: "inputc"
  ui[3]: "inputd"
  ui[4]: "inpute"
  ui[5]: "inputf"
  ui[6]: "inputg"
  ui[7]: "inputh"

  # Outputs
  uo[0]: "output1"
  uo[1]: "output2"
  uo[2]: "output3"
  uo[3]: "output4"
  uo[4]: "output5"
  uo[5]: "output6"
  uo[6]: "output7"
  uo[7]: "output8"

  # Bidirectional pins
  uio[0]: ""
  uio[1]: ""
  uio[2]: ""
  uio[3]: ""
  uio[4]: ""
  uio[5]: ""
  uio[6]: ""
  uio[7]: ""

  # Analog pins - make sure to also set "analog_pins" above, else the pins won't be connected
  # ua[0]: ""
  # ua[1]: ""
  # ua[2]: ""
  # ua[3]: ""
  # ua[4]: ""
  # ua[5]: ""

# Do not change!
yaml_version: 6
```

## Building for ULX3S

```bash
cd /mnt/c/workspace/ttsky-UART-FSM-TRNG-Lab/ulx3s


```

## 


## Purchase 

https://app.tinytapeout.com/prepurchase


## Links, references, and inspiration

- https://www.fpga4fun.com/SPI2.html<br />

