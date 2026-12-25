---
layout: post
title: "Generating ULX3S Pinout Diagrams"
date: '2026-09-29'
author: gojimmypi
description: "Generating ULX3S UART pin mapping Markdown and PNG pinout diagrams from LPF constraints with Python scripts."
tags:
- ULX3S
- FPGA
- Radiona
- UART
- Python
- Pinout
- LPF
- WIP
---

# Create ULX3S Pinout

## Generate Data

```bash
    ./generate-data-from-lpf.py ulx3s     boards/ulx3s/constraints/ulx3s-uart-pinout.lpf     --include aliases     --markdown output/ulx3s/PIN-MAPPING-UART.md
```

## Create Image

```bash
    ./generate-pinout.py ulx3s --format png
```
