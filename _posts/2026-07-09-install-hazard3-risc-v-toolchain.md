---
layout: post
title: "Installing Hazard3 RISC-V toolchain"
description: "A step-by-step guide to installing and configuring the Hazard3 RISC-V GNU toolchain, GDB, and OpenOCD under Windows Subsystem for Linux (WSL) for FPGA and embedded development."
date: '2026-07-09'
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


```bash
cd /mnt/c/workspace

git clone https://github.com/Wren6991/Hazard3.git

git fetch
git pull origin stable
git submodule update --init --recursive

# Confirm toolchain

command -v yosys
command -v nextpnr-ecp5
command -v ecppack
command -v ujprog
command -v riscv32-unknown-elf-gcc
command -v riscv32-unknown-elf-gdb
command -v riscv-openocd
```

If RISC-V not found, check if just missing from path

```bash
ls /opt/riscv/
ls -l /opt/riscv/bin/riscv32-unknown-elf-{gcc,gdb,objcopy,objdump}

/opt/riscv/bin/riscv32-unknown-elf-gcc --version
/opt/riscv/bin/riscv32-unknown-elf-gcc -dumpfullversion
```

Otherwise install

```bash
cd /mnt/c/workspace

git clone --recursive https://github.com/riscv-collab/riscv-gnu-toolchain.git

cd riscv-gnu-toolchain

./configure \
    --prefix=/opt/riscv/gcc15 \
    --with-arch=rv32imac_zicsr_zifencei_zba_zbb_zbkb_zbs \
    --with-abi=ilp32


sudo mkdir -p /opt/riscv/gcc15
sudo chown "$USER":"$USER" /opt/riscv/gcc15

make -j"$(nproc)"
```

Test compile

```bash
cat >/tmp/h3-isa-test.c <<'EOF'
int test(int a, int b)
{
    return (a * b) ^ (a << 3);
}
EOF

/opt/riscv/bin/riscv32-unknown-elf-gcc \
    -march=rv32imac_zicsr_zifencei_zba_zbb_zbkb_zbs \
    -mabi=ilp32 \
    -O2 \
    -c /tmp/h3-isa-test.c \
    -o /tmp/h3-isa-test.o

ls  /tmp/h3-isa-test.c
ls  /tmp/h3-isa-test.o


# Next test:
cat >/tmp/h3-link-test.c <<'EOF'
volatile unsigned result;

int main(void)
{
    result = 1234567 / 89;
    return 0;
}
EOF

/opt/riscv/bin/riscv32-unknown-elf-gcc \
    -march=rv32imac_zicsr_zifencei_zba_zbb_zbkb_zbs \
    -mabi=ilp32 \
    -Os \
    -nostartfiles \
    -Wl,-e,main \
    /tmp/h3-link-test.c \
    -o /tmp/h3-link-test.elf

/opt/riscv/bin/riscv32-unknown-elf-readelf -h /tmp/h3-link-test.elf
/opt/riscv/bin/riscv32-unknown-elf-objdump -d /tmp/h3-link-test.elf | less
/opt/riscv/bin/riscv32-unknown-elf-gcc -print-multi-lib
```

Confirm expected output:

```text
/opt/riscv/bin/riscv32-unknown-elf-readelf -h /tmp/h3-link-test.elf
/opt/riscv/bin/riscv32-unknown-elf-objdump -d /tmp/h3-link-test.elf | less
/opt/riscv/bin/riscv32-unknown-elf-gcc -print-multi-lib
ELF Header:
  Magic:   7f 45 4c 46 01 01 01 00 00 00 00 00 00 00 00 00
  Class:                             ELF32
  Data:                              2's complement, little endian
  Version:                           1 (current)
  OS/ABI:                            UNIX - System V
  ABI Version:                       0
  Type:                              EXEC (Executable file)
  Machine:                           RISC-V
  Version:                           0x1
  Entry point address:               0x10094
  Start of program headers:          52 (bytes into file)
  Start of section headers:          772 (bytes into file)
  Flags:                             0x1, RVC, soft-float ABI
  Size of this header:               52 (bytes)
  Size of program headers:           32 (bytes)
  Number of program headers:         3
  Size of section headers:           40 (bytes)
  Number of section headers:         8
  Section header string table index: 7
.;
rv32i/ilp32;@march=rv32i@mabi=ilp32
rv32iac/ilp32;@march=rv32iac@mabi=ilp32
rv32ic/ilp32;@march=rv32ic@mabi=ilp32
rv32im/ilp32;@march=rv32im@mabi=ilp32
rv32ima/ilp32;@march=rv32ima@mabi=ilp32
rv32imac/ilp32;@march=rv32imac@mabi=ilp32
rv32imc/ilp32;@march=rv32imc@mabi=ilp32
gojimmypi:/mnt/c/workspace/Hazard3
$
```

Add RISC-V to path as desired:

```bash
export PATH="/opt/riscv/bin:$PATH"
hash -r
```

or permanently:

```bash
grep -qxF 'export PATH="/opt/riscv/bin:$PATH"' ~/.bashrc ||
    echo 'export PATH="/opt/riscv/bin:$PATH"' >> ~/.bashrc

source ~/.bashrc
```

