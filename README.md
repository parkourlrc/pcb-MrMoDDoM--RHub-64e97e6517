# RHub - WIP

**RHub** is an open-source hardware and firmware project for a **Remote controllable USB Hub** that allows you to **control the power state of USB ports remotely from your computer**.  
It’s designed to be simple, reliable, and easily integrable into test benches, automation setups, or personal workspace tools.

> ⚠️ **Work in Progress**  
> RHub is currently in **open beta**, version **v0.1**.  
> The project is developed in collaboration with [**Ceres**](https://ceres-c.it/) at the [**MuHack hackerspace**](https://muhack.org/).

![RHub](images/RHub_v0.1.png)

---

## 🔧 Key Features

- ✅ Remote USB port on/off switching
- ✅ USB control via serial or HID commands[TBD]
- ✅ Based on the **RP2040** microcontroller
- ✅ Low power and compact design
- ✅ Plug & play support on most OSes (no drivers required)
- ✅ Open hardware & firmware

---

## 📦 Hardware Components

- 🧠 **Raspberry Pi RP2040**
- 🔌 Generic USB2.0 HUB controller
- ⚡ Power switches (e.g., load switches, MOSFETs)
- 🟢 Status LEDs for port state[TBD]

---

## 📐 Schematic & Case

You can find the full schematic in **hardware/rhub/**

STEP file for cases will come soon(TM)

> Designed with [KiCad](https://kicad.org).

---

## 💻 Software Overview

The firmware for RHub is written in **MicroPython for RP2040**.  
ATM as first version, it listens for commands over **USB Serial** and controls individual power lines to each USB port accordingly.

Basic features include:

- Serial command interface
- Power toggling for each port

---


