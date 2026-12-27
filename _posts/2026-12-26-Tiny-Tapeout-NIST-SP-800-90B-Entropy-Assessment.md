---
layout: post
title: "Tiny Tapeout TRNG Exploerer GF26a SP800-90B Entropy Assessment"
date: '2026-12-26'
author: gojimmypi
description: "How to use the NIST SP800-90B Entropy Assessment tool with the Tiny Tapeout TRNG Explorer GF26a"
tags:
- UART
- FSM
- Finite State Machine
- TinyTapeout
- TRNG
- WIP
---

NIST has a [SP800-90B Entropy Assessment](https://github.com/usnistgov/SP800-90B_EntropyAssessment).


Install requirements

```bash
# cd /mnt/c/workspace

sudo apt-get update
sudo apt-get install -y \
  build-essential \
  libbz2-dev \
  libdivsufsort-dev \
  libjsoncpp-dev \
  libssl-dev \
  libmpfr-dev \
  libgmp-dev

git clone https://github.com/usnistgov/SP800-90B_EntropyAssessment.git

pushd SP800-90B_EntropyAssessment/cpp
make
popd

pushd selftest
./selftest
popd

mkdir -p ./tt-captures
```

Expect output like:

```text
time ./selftest 2>&1 | tee selftest.log
biased-random-bits.bin:
Maximum delta: 5.54540441344287e-12
biased-random-bytes.bin:
biased-random-bytes.res: Significant difference for Bitstring LZ78Y Prediction Estimate: min entropy (reference: 0.04192514875535195 new: 0.041925148869130791 delta: 1.13778840515888e-10)
biased-random-bytes.res: Significant difference for Bitstring MultiMMC Prediction Estimate: min entropy (reference: 0.041925153682126653 new: 0.041925153523452385 delta: 1.58674268169179e-10)
biased-random-bytes.res: Significant difference for Literal Lag Prediction Estimate: min entropy (reference: 0.46625826502784795 new: 0.4662582648795216 delta: 1.48326351201433e-10)
biased-random-bytes.res: Significant difference for Bitstring MultiMCW Prediction Estimate: min entropy (reference: 0.041925133646315872 new: 0.04192513346055822 delta: 1.85757652315655e-10)
biased-random-bytes.res: Significant difference for Bitstring MultiMMC Prediction Estimate: P_local (reference: 0.9713578878098017 new: 0.97135788791663613 delta: 1.06834430191327e-10)
biased-random-bytes.res: Significant difference for Bitstring MultiMCW Prediction Estimate: P_local (reference: 0.9713579012997926 new: 0.97135790142486211 delta: 1.25069510303888e-10)
biased-random-bytes.res: Significant difference for Bitstring Lag Prediction Estimate: min entropy (reference: 0.042001643639251546 new: 0.042001643772653606 delta: 1.33402060231713e-10)
Maximum delta: 1.85757652315655e-10
data.pi.bin: Maximum delta: 4.32986979603811e-15
normal.bin:
Maximum delta: 3.5527136788005e-15
rand1_short.bin: Maximum delta: 4.77395900588817e-15
rand4_short.bin: Maximum delta: 2.44249065417534e-15
rand8_short.bin: Maximum delta: 3.4173055689894e-12
ringOsc-nist.bin: ringOsc-nist.res: Significant difference for Literal MultiMCW Prediction Estimate: P_local (reference: 0.81760774776600598 new: 0.81760774794770807 delta: 1.8170209781232e-10)
ringOsc-nist.res: Significant difference for Literal MultiMCW Prediction Estimate: min entropy (reference: 0.29051922736594488 new: 0.29051922704532573 delta: 3.20619142346601e-10)
Maximum delta: 3.20619142346601e-10
truerand_1bit.bin:
Maximum delta: 5.30686605770825e-14
truerand_4bit.bin:
Maximum delta: 3.47499806707674e-14
truerand_8bit.bin: Maximum delta: 1.00808250635964e-13

real    2m23.299s
user    2m11.094s
sys     0m6.656s
```

Generate 4 files, See the [capture_trng_raw_uart.py](https://github.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/blob/main/test-hw/capture_trng_raw_uart.py)

```bash
# From the SP800-90B_EntropyAssessment directory:

curl -fL -O https://raw.githubusercontent.com/gojimmypi/ttgf-UART-FSM-TRNG-Lab/refs/heads/main/test-hw/capture_trng_raw_uart.py
chmod +x capture_trng_raw_uart.py
python3 capture_trng_raw_uart.py --help
```

Determine which port to use:

```bash
PORT=/dev/ttyS3
ls -l "$PORT"
```


| Proposed filename    | Entropy source            | UART source selection | Stream command | Purpose                              |
| -------------------- | ------------------------- | --------------------- | -------------- | ------------------------------------ |
| `tt-lfsr.bin`        | Deterministic LFSR        | `S0`                  | `Bxx`          | Negative control                     |
| `tt-ro0.bin`         | Single ring oscillator    | `S1`                  | `Bxx`          | Individual oscillator entropy        |
| `tt-rox.bin`         | Combined ring oscillators | `S2`                  | `Bxx`          | Combined oscillator entropy          |
| `tt-mix.bin`         | Mixed entropy source      | `S3`                  | `Bxx`          | Normal raw operating mode            |
| `tt-conditioned.bin` | Conditioned TRNG output   | `S3`                  | `Cxx`          | Evaluate conditioning effectiveness  |

For WSL1, native USB is not avilable for the `--gpio` option, so call the Windows `/mnt/c/Windows/py.exe` and use `PORT=COM3` from WSL:

```text
/mnt/c/Windows/py.exe -3 capture_trng_raw_uart.py \
  --port "$PORT" \
  --gpio \
  --bytes 1024 \
  --progress \
  --out ./tt-captures/tt-mix-test.bin
```

Inspect the captured data:

```bash
wc -c tt-captures/tt-mix-test.bin
sha256sum tt-captures/tt-mix-test.bin
xxd -l 256 tt-captures/tt-mix-test.bin
```

Check the bit distribution:

```
python3 - <<'PY'
from pathlib import Path

data = Path("tt-captures/tt-mix-test.bin").read_bytes()
bits = len(data) * 8
ones = sum(bin(b).count("1") for b in data)
zeros = bits - ones

print(f"Bytes: {len(data)}")
print(f"Bits:  {bits}")
print(f"Zeros: {zeros} ({100 * zeros / bits:.4f}%)")
print(f"Ones:  {ones} ({100 * ones / bits:.4f}%)")
PY
```

```
time /mnt/c/Windows/py.exe -3 capture_trng_raw_uart.py \
  --port COM3 \
  --gpio \
  --bytes 1000000 \
  --progress \
  --out ./tt-captures/tt-mix.bin
```