---
layout: post
title: "WWVB Receiver"
permalink: /WWVB-Receiver/
redirect_from:
  - /wwvb-receiver/
description: "WWVB Receiver for receiving analog time signals using RCC02 C03A with CME6005 chip. aka WVB-0860N-03A"
date: '2026-11-18'
author: gojimmypi
tags:
- Time
- Clock
- Standard
- NIST
- WWVB
- CME6005
- DCF77
- RCC02 
- RCC02-C03A
- WVB-0860N-03A
- Enclosure
---

Some notes for the `RCC02 C03A` using the `CME6005` chip for a US 60KHz WWVB Radio Receiver. This board converts the time codes on a transmitted 60 kHz carrier to a Demodulated digital 3.3v signal.

This all started when I saw a [tweet from NIST](https://x.com/NIST/status/2122814290767892987?a=luVwlOchgfyPqIzgFLw&s=20).

> _For more than a century, NIST radio stations have made the precise time available for free to everyone in the United States._

That link was for [WWV and WWVH Digital Time Code and Broadcast Format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code).
I was instead interested in the similar but different [WWVB Analog Time Code](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwvb),
in particular the [NIST Special Publication 432 Time and Frequency Services](https://tf.nist.gov/general/pdf/1383.pdf),
chapter 2 (copy [here](../docs/NIST-Time-and-Frequency-Services-Publication-432-doc-1383.pdf))

I bought [this WVB-0860N-03A](https://www.amazon.com/dp/B0DGXF58JZ), certainly not the least expensive WWVB receiver, but it was one in
stock, with some confirmed reviews, and most importantly: and explicit 60KHz. Some of the others had bad reviews, which I assume were for various
other frequencies used in other countries, and not the 60KHz used in the US. Specifically this description was included on the product page:

> * This radio timing module model is WVB-0860N-03A, which is suitable for US radio clock adjustment, not for other countries.
> * It is mainly used for radio clocks that require high-precision time synchronization, such as clock systems in homes, offices, schools, hospitals and other places.
> * The receiving module operates at 60KHz, which is one of the commonly used broadcast frequencies for US radio clocks.
> * It is specially designed to be compatible with US radio clock systems and can accurately receive and decode broadcast signals to adjust clock accuracy and time synchronization.
> * As a single-frequency module, it can only receive 60KHz signals in this frequency band.

Read other descriptions carefully, ymmv.

I'm not sure why it is advertised as a `WVB-0860N-03A` as the PC board in the picture is clearly marked `RCC02-C03A`.

It uses a [CMax CME6005 Long Wave Radio Controlled Signal Receiver IC](../docs/CMax_CME6005_2022.pdf).

Oddly, there's a big blob of black-something covering the chip (or bare die?), and white paint on the back as a feeble attempt to hide the circuit. Not sure
what the big deal is to hide it - as there's a reference schematic on page two of the [CME6005 Application Note](../docs/CME6005-AN001-A1-1.pdf)

## Region

Location matters: DCF77, WWVB, JJY40, JJY60, MSF

- [DCF77](https://en.wikipedia.org/wiki/DCF77) German 77.5 kHz
- [WWVB](https://en.wikipedia.org/wiki/WWVB) Fort Collins USA 60 kHz
- [MSF](https://en.wikipedia.org/wiki/Time_from_NPL_(MSF)) Anthorn UK 60 kHz
- [JJY](https://en.wikipedia.org/wiki/JJY) Japan 40 kHz (Fukushima) and 60 kHz (Saga)


## Pinout

The board is poorly labeled on 3 of the 4 pins: `Vdd`, `P`, and `T`. 

| CME6005 pin  | Function                 | Connection             |
| ------------ | ------------------------ | ---------------------- |
| `G` (blank)  | Ground                   | GND                    |
| `V`          | Power supply             | 1.1 to 3.3 V           |
| `T` (TCO)    | Demodulated time signal  | MCU/FPGA digital input |
| `P` (PON)    | Power enable, active low | Pull low to enable     |

Do not add pull-up or pull-down resistors to the CME6005. Refer to [the application note](https://aitendo3.sakura.ne.jp/aitendo_data/product_img/test/D606C/CME6005-AN001-A1-1.pdf).

![RCC02-C03A-Pinout.png](../images/wwvb/RCC02-C03A-Pinout.png)

> If PON is connected to GND, the receiver will be activated. The setup time is typically 0.5 sec after applying GND to this pin. If PON is connected to VCC, the receiver will switch to Power Down mode. 

> The serial signal of the time-code transmitter can be directly decoded by a micro controller. Details about the time-code format of several transmitters are described separately. If TCO is connected, TCON must be open or counterwise. 

Do not confuse with the `CMMR-6P-60` example implementation board from CMax (see [CMMR-6P Receiver module](../docs/CMMR-6P-A2-1.pdf)). The reference schematic is still helpful:

![CMMR-6P-Circuit-Diagram.png](../images/wwvb/CMMR-6P-Circuit-Diagram.png)

## Orientation

The ferrite core antenna should be oriented perpendicular to the direction of the WWVB transmitter in Fort Collins, Colorado. 

Avoid pointing either end of the ferrite rod toward Colorado; the antenna has a sharp signal null directly off its tips.

Winding position in middle or end of the ferrite rod is not critical and does not introduce a directional preference.

Keep away from metal including steel studs, copper pipes, window frames, etc.

Gently ensure twisting the wires between the demodulator and the ferrite rod. Despite the color, the wire is enamel coated as thin insulation. Handle wirh care. 

Do not route the ferrite wire directly parallel and close to the core. Do not create a full loop.

## Enclosure

I created a simple enclosure for the RCC02-C03A board and ferrite antenna:

[github.com/gojimmypi/WWVB-Enclosure](https://github.com/gojimmypi/WWVB-Enclosure)

## Reference code

From [The Software of the CME6005](http://www.c-max-time.com/tech/software6005.php):


```
char days_per_month[] = {0,31,28,31,30,31,30,31,31,30,31,30,31};    /* days per month */
char program_tact;                                                  /* counter, from 0 to 127, is increment every 7,8125ms, base for program clock */
char transmitter_tact;                                              /* as "program_tact", base for transmitter clock */
char counter1;                                                      /* as transmitter clock, from 0 to 255*/

signed char tco[256];                                               /* array, where positive output from CME6005 is saved */
signed char correlation_function[128];                              /* array, in which correlation values are saved
                                                                       (used in second and minute synchronisation) */
char index_max_correlation_function;                                /* position of maximum correlation value in array */
signed char tco_decode[60];                                         /* save bit information */
int value;                                                          /* general variable */

unsigned int stepmotor_time;                                        /* time in seconds starting at 0:00:00*/
unsigned int stepmotor_position;                                    /* quantity already outputted impulses (used to control impulse output)*/

char state;                                                         /* state of reception (output by display)*/
char mode;                                                          /* set mode */
char counter4, counter5, counter6;                                  /* counters */
char second_receive, second_clock;                                  /* time variables; used by program clock and char transmitter clock*/
char hour_receive, hour_clock, hour_old, hour_alarm;  minute_receive, minute_clock, minute_alarm;

char weekday_receive, weekday_clock;    
unsigned int day_receive, day_per_year;
char day_clock;

char month_receive, month_clock;
char year_clock, year_receive;

void main(void);                                                    /* main program */
void init_NEC();                                                    /* initialise microcontroller NEC 78P014*/
void init_LCD();                                                    /* initialise LCD*/
void init();                                                        /* variable definitions */
void program_clock();                                               /* program clock */
void transmitter_clock;                                             /* transmitter clock */
void display();                                                     /* display control */
void alarm();                                                       /* alarm function */
void step_motor();                                                  /* impulse output control */

bit second_synchronization();                                       /* second synchronisation */
bit minute_synchronization();                                       /* minute synchronisation */
bit check_minute();                                                 /* check minute begin */
bit read_telegram();                                                /* read telegram */
bit decode();                                                       /* single bit decoding */
bit comparison();                                                   /* comparison of two telegrams */

interrupt[INTTM3_vect] void timerinterrupt();                       /* clock timer interrupt routine */
interrupt[INTP3_vect] void set_mode();                              /* interrupt routine "button Mode" */
interrupt[INTP2_vect] void next();                                  /* interrupt routine "button Next" */
```

## Other Similar Boards

For an excellent review of many other similar boards, check out [Jean-Francois-Mainguet's blog](https://science.mainguet.org/tech/dcf77/dcf77_01.htm). It
is in French, easily translated. I've also consolidated and saved it to a [PDF](../docs/DCF77-combined-translated-Jean-Francois-Mainguet.pdf) as there's a lot
of valuable information there. It is specific to the European DCF77 at 77.5 kHz in Germany, but culminates with an [impressive implementation](https://science.mainguet.org/tech/dcf77/dcf77_07.htm).


## Resources, Inspiration, Credits, and Other Links

- [The Software of the CME6005](http://www.c-max-time.com/tech/software6005.php), a [PDF saved here](../docs/Technology-The-Software-of-the-CME6005.pdf)
- [Jean-Francois Mainguet's DCF77 (German 77.5 kHz) receiver module investigation](https://science.mainguet.org/tech/dcf77/dcf77_03.htm), a [PDF saved here](/docs/DCF77-combined-translated-Jean-Francois-Mainguet.pdf).
- [F6HCC DCF77 (German 77.5 kHz) Decoder](http://f6hcc.free.fr/dcf77.htm), a [PDF saved here](../docs/F6HCC-DCF77-receiver.pdf) with awesome information.
- [github.com/hzeller/txtempus](https://github.com/hzeller/txtempus) Radio time station transmitter using the Raspberry Pi and Nvidia Jetson. ([discussion](https://github.com/hzeller/txtempus/issues/8))
- [github.com/harlock974/time-signal](https://github.com/harlock974/time-signal) A multiband time signal radio transmitter for Raspberry Pi.
- [Hackaday WWVB Repeater](https://hackaday.com/2025/08/07/a-repeater-for-wwvb/): [github.com/emmby/WatchTower](https://github.com/emmby/WatchTower)
- [Hacking Time: Spoofing Atomic Clocks with Audio Harmonics](https://josephhall.org/blog/texture-of-time-wwvb/)
- [WWV and WWVH Digital Time Code and Broadcast Format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code)
- [NIST Special Publication 432 Time and Frequency Services](https://tf.nist.gov/general/pdf/1383.pdf)