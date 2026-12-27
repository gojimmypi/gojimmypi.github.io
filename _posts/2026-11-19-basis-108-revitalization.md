---
layout: post
title: "Basis 108 (Apple II compatible) Revitalization"
permalink: /Basis-108-Revitalization/
redirect_from:
  - /basis-108-revitalization/
description: "Bringing an Apple II compatible Basis 108 out of storage and checking its power supply and operation."
date: '2026-11-19'
author: gojimmypi
tags:
- Apple II
- Basis 108
- WIP
---

The Basis 108 is the first serious computer I owned. My grandparents bought it for me. Best gift ever!



Supply voltages: `+5.0`, `+11.8`, `-12.0`, `-5.2`

Full load power output: `+5v`: 2.5 amp, `-5V`: 250 ma, `+12v`: 1.5 amp (~ 2.5 amp intermittent**), `-12V`: 250 ma

```
  7    - 5 Volts              0.25 Amps
  6    -12 Volts              0.25 Amps
  5    +12 Volts              1.0  Amps (1.5 amp?)
  4    + 5 Volts              4.0  Amps (2.5 amp?)
  3   --nc--
  2    GND
  1    GND
```

| Pin | Voltage | Current | Notes          |
| --- | ------- | ------- | -------------- |
| 7   | -5 V    | 0.25 A  |                |
| 6   | -12 V   | 0.25 A  |                |
| 5   | +12 V   | 1.0 A   | Possibly 1.5 A |
| 4   | +5 V    | 4.0 A   | Possibly 2.5 A |
| 3   | NC      | -       | Not connected  |
| 2   | GND     | -       | Ground         |
| 1   | GND     | -       | Ground         |


* [Power Supplies & Cooling](https://gswv.apple2.org.za/a2zine/faqs/Csa2POWER.html)