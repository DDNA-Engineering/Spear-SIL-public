<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/kform-logo-inverse.png">
  <img src="docs/kform-logo.png" width="180" alt="Kform">
</picture>

# Kform SPEAR SDK + SIL

**Build C and C++ applications for Kform SPEAR. Run the same application in simulation and on the board.**

[Download the free SDK + SIL](https://github.com/DDNA-Engineering/Spear-SIL-public/releases/download/v1.0.0-rc3/SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow.zip) · [Developer page](https://ddna-engineering.github.io/Spear-SIL-public/) · [All releases](https://github.com/DDNA-Engineering/Spear-SIL-public/releases)

Windows and Linux x86-64 · Python 3.11+ · C11 and C++17 · STM32H563

</div>

[Developer wiki](https://github.com/DDNA-Engineering/Spear-SIL-public/wiki) · [Inside the kit](#inside-the-kit) · [Quick start](#quick-start) · [Simulator controls](#simulator-controls) · [Troubleshooting](#troubleshooting)

## Choose your download

Version **1.0.0-rc3** is a release candidate. Both ZIPs contain the SDK, the software-in-the-loop simulator (SIL), a prebuilt Arm motion demo, examples, developer documentation and precompiled board libraries. Your source stays on your machine. No SPEAR hardware, firmware repository or GitHub account is needed to try the demo.

| Free download | Physical SPEAR interfaces | Size | Verify |
| --- | --- | ---: | --- |
| **[Ethernet + Wi-Fi HaLow](https://github.com/DDNA-Engineering/Spear-SIL-public/releases/download/v1.0.0-rc3/SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow.zip)** | Ethernet with manual switching to HaLow | 4.91 MB | [SHA-256](https://github.com/DDNA-Engineering/Spear-SIL-public/releases/download/v1.0.0-rc3/SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow.zip.sha256) |
| [Ethernet only](https://github.com/DDNA-Engineering/Spear-SIL-public/releases/download/v1.0.0-rc3/SPEAR-SDK-1.0.0-rc3-Ethernet.zip) | Ethernet | 3.37 MB | [SHA-256](https://github.com/DDNA-Engineering/Spear-SIL-public/releases/download/v1.0.0-rc3/SPEAR-SDK-1.0.0-rc3-Ethernet.zip.sha256) |

Both editions simulate both connections. Choose by the **board** you intend to program. Use the named release ZIPs above. GitHub's green Code button and automatically generated source archives contain just this public guide and website.

## Inside the kit

Paths below are relative to the extracted SDK folder. Keep the directory structure intact.

| Task | Files in each release ZIP |
| --- | --- |
| Set up the kit | `README.md`, `requirements.txt` and `requirements-arm.txt` cover setup and Python dependencies. |
| Run the [motion demo](#quick-start) | `spear.py` runs the virtual board and dashboard. `platform/demo/motion.elf` is the prelinked Arm demo. `platform/windows-x86_64/` and `platform/linux-x86_64/` hold the host runtimes. |
| Create [your first app](#your-first-app) | `sdk.py` verifies, creates, builds and flashes projects. Start with `examples/telemetry/app.c` for sensors or `examples/motion/app.cpp` for motion-triggered photos. |
| Read the [application API](#application-api) | `sdk/include/spear.h` defines the C interface and data types. `sdk/README.md` explains callbacks, units, storage and [networking](#networking). |
| Check [timing](#simulation-and-timing) | `examples/calibration/app.c` and `calibrate.py` compare a fixed workload with a physical board. |
| Build for [SPEAR hardware](#deploy-to-spear) | `platform/board/` contains compiled board libraries, the linker script and the edition’s network profile. See [SPEAR specifications](#spear-specifications). |
| Check files and terms | `manifest.json` holds the file hashes. `NOTICES.md` and `licenses/` cover third-party components. |

## SPEAR specifications

The **PCBA V02 development kit** runs applications onboard and serves a local dashboard for live video, recordings, orientation and battery readings.

| Component | Hardware and SDK firmware |
| --- | --- |
| Processor | STM32H563 · Arm Cortex-M33 configured for 32 MHz in this firmware |
| On-chip memory | 640 KiB SRAM and 2 MiB flash, with 16 KiB of flash reserved for settings |
| External memory | 32 MiB SDRAM, including a 16 MiB application workspace |
| Network | Ethernet by default. The dual-interface kit adds Wi-Fi HaLow with manual switching. |
| Setup and debug | USB serial for network setup and ST-LINK over SWD for programming |
| Visible camera | 5 MP OV5640 with autofocus. JPEG photos at 640 × 480, 1280 × 960 or 2592 × 1944. |
| Live view | MJPEG at 160 × 120, 320 × 240 or 640 × 480 |
| SD storage | FAT16 or FAT32. JPEG photos and 640 × 480 `.MJP` clips targeting up to 4 fps. |
| Motion | Three-axis accelerometer and three-axis gyroscope with relative orientation tracking |
| Power | USB bench power and BQ25628E battery voltage and current monitoring. Charging is off at startup. |

The development kit uses the visible camera only. The thermal module is disconnected. The [simulator](#simulation-and-timing) generates synthetic images and sensor readings.

## Quick start

Install 64-bit [Python](https://www.python.org/downloads/) 3.11 or newer with pip and virtual environment support. Download the ZIP and its checksum to the same directory. The commands below use the dual-interface edition. For Ethernet only, substitute `SPEAR-SDK-1.0.0-rc3-Ethernet.zip` and its matching folder name.

### Windows PowerShell

From your downloads directory, compare the SHA-256 value with the published checksum before extracting.

```powershell
$zip = "SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow.zip"
$expected = (Get-Content -LiteralPath "$zip.sha256" -Raw).Split(" ")[0]
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw "Checksum mismatch" }
Expand-Archive -LiteralPath $zip -DestinationPath .
Set-Location "SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow"
python -m venv .venv
.\.venv\Scripts\python.exe sdk.py verify
.\.venv\Scripts\python.exe -m pip install -r requirements-arm.txt
.\.venv\Scripts\python.exe spear.py --arm --halow --port 8766
```

### Linux

From your downloads directory, run the following in a shell with `unzip` and `sha256sum`.

```bash
sha256sum -c SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow.zip.sha256 &&
unzip SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow.zip &&
cd SPEAR-SDK-1.0.0-rc3-Ethernet-HaLow &&
python3 -m venv .venv &&
.venv/bin/python sdk.py verify &&
.venv/bin/python -m pip install -r requirements-arm.txt &&
.venv/bin/python spear.py --arm --halow --port 8766
```

### See the virtual board respond

1. Open the [dashboard](http://127.0.0.1:8766/) and [application status](http://127.0.0.1:8766/api/app/status) on the machine running the simulator. Check for `"name": "motion"`, `"running": true`, `"transport": "HaLow"` and advancing frame counts.
2. In the **running simulator terminal**, enter `motion 0 0 1000 45000 0 0`. This injects 45 degrees per second of rotation about the X axis.
3. After a second, open **SD card** on the dashboard. The motion app saves a JPEG of the simulated scene. Look for `saved` and `last_photo` in status.
4. Enter `motion 0 0 1000 0 0 0` to stop rotating. Enter `quit` to stop the simulator. Add `--state build/board-1` at launch to keep the virtual SD card and settings across runs.

The initial demo needs no compiler. The pip installation downloads dependencies. In the remaining examples, use `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux wherever you see `python`, or activate the virtual environment.

### Simulator controls

Enter these commands at the running simulator prompt. Refresh [app status](http://127.0.0.1:8766/api/app/status) to read the results.

| Command | Result |
| --- | --- |
| `status` | Prints simulated time, frame count, capture errors and the ship request flag in the terminal. |
| `motion 0 0 1000 45000 0 0` | Triggers the motion example. The first three values are acceleration in mg, the last three are rotation in millidegrees per second. |
| `motion 0 0 1000 0 0 0` | Stops rotation. Wait at least five seconds after the last save before starting another rotation. |
| `battery 3650` | Sets the simulated battery voltage to 3650 mV. Read `metrics.battery_mv` after the next sensor update. |
| `fault camera 1` then `fault camera 0` | Simulates a camera timeout, then restores capture. Enter each command separately. |
| `quit` | Exits the simulator. Stop any recording in the dashboard first to finalize the file. |

## Your first app

Install GCC and G++ for a native build. Use MinGW-w64 UCRT on Windows or GCC/G++ with glibc on Linux. Put both compilers on PATH. Run commands from the extracted SDK directory.

```sh
python sdk.py init my-app
python sdk.py build my-app
python spear.py --app build/apps/my-app --port 8766
```

The telemetry starter publishes sensor values at [GET /api/app/status](http://127.0.0.1:8766/api/app/status). Stop the simulator, edit `my-app/app.c`, rebuild and relaunch. To create a C++ motion app instead, run `python sdk.py init camera-app --example motion`.

### Application API

The platform owns the main loop. Define exactly one `const spear_app_t spear_app` per application. For example, replace the contents of `my-app/app.c` with this complete application.

```c
#include "spear.h"

static void sample(const spear_sample_t *s) {
    if (s->imu_valid) {
        spear_publish("vertical_mg", s->accel_mg[2]);
    }
}

const spear_app_t spear_app = {
    .api_version = SPEAR_API_VERSION,
    .name = "vertical",
    .tick_ms = 50,
    .tick = sample
};
```

| Callback or function | What it does |
| --- | --- |
| `start()` | Runs once at startup. Return zero to continue. |
| `tick(sample)` | Reads a sensor snapshot. Check validity flags before using the readings. |
| `frame(frame, sample)` | Receives a borrowed JPEG. Consume it or copy it before returning. |
| `sleep_changed(sleeping)` | Responds to retained sleep and wake transitions. |
| `spear_publish(key, value)` | Publishes up to 12 named signed integer metrics. |
| `spear_workspace()` | Provides up to 16 MiB of application SDRAM. Check for a null pointer. |
| `spear_save_frame(name)` | Saves a JPEG from the frame callback when recording is inactive. |
| `spear_ready_links()` | Returns a bitmask of ready Ethernet and HaLow interfaces. |
| `spear_millis()` | Reads unsigned milliseconds since startup. |

Callbacks are synchronous. Keep them short so that networking, camera capture and sensor polling can continue. The build includes all C and C++ files under your application directory. Keep desktop client code in a separate directory. See `sdk/include/spear.h` and `sdk/README.md` in the ZIP for the full contract, units, limits and error values.

## Networking

- Omit `--halow` for simulated Ethernet. Add it for simulated Wi-Fi HaLow. Both use the local HTTP dashboard and the same application callbacks.
- For a live handoff, use `python spear.py --arm --port 80` if port 80 is available and permitted. Start at `http://127.0.0.1/`. Under **Connection**, select **Wi-Fi HaLow** and switch. Confirm at `http://127.0.0.2/` and reconnect any streams. Select Ethernet to switch back.
- A companion application can read `GET /api/app/status` on the active address. Check `transport`, `ethernet_ready`, `halow_ready`, `metrics`, `ticks`, `frames` and `timing`. The bundled guide documents handoff requests, timeouts and destination confirmation.
- The virtual network runs on loopback. Physical SPEAR uses its assigned network address. Use an isolated development network for the board's unauthenticated HTTP service. Keep credentials out of simulator storage and public issues.

## Deploy to SPEAR

Use a compatible SPEAR STM32H563 PCBA V02, an ST-LINK probe, [Arm GNU Toolchain 13.3.Rel1](https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads) for `arm-none-eabi` and [STM32CubeProgrammer](https://www.st.com/en/development-tools/stm32cubeprog.html). Put the toolchain and programmer CLI on PATH. Rebuild for the board and run the linked Arm application in the SIL first.

```sh
python sdk.py build my-app --target both
python spear.py --arm --app build/apps/my-app --port 8766
```

Use `--target board` if you only have the Arm compiler. In the binary kit this also supports `--arm`. The output directory includes the board ELF, BIN, HEX, linker map and a `build.json` manifest. Only use files listed in the latest manifest.

**Programming replaces the board firmware with a complete image containing your application.** Ethernet and HaLow carry application traffic. Programming uses ST-LINK. With the correct probe serial number, inspect the proposed command first.

```sh
python sdk.py flash build/apps/my-app --serial PROBE_SERIAL --dry-run
```

When ready to write, verify and reset the intended board, run the same command without `--dry-run`. Avoid a mass erase. The last 16 KiB of flash is reserved for settings. After reboot check the device's `/api/app/status` for your application name and advancing counters.

**Radio configuration.** The dual-interface build starts on Ethernet. The v0.2.6 schematic specifies a Quectel FGH100MABMD module with a Morse Micro MM6108. The included EU reference configuration (MF08551) is marked **Not Certified**. Confirm the fitted module, region, antenna and approved RF configuration before transmitting. On a suitably configured board, use the [SPEAR setup app](https://kform-spear.vercel.app) over USB to provision the network. Switch from Ethernet through the dashboard.

## Simulation and timing

| Mode | Intended use |
| --- | --- |
| Native SIL | Fast functional checks of telemetry, storage, camera callbacks and network switching. CPU timing is unmeasured. |
| Arm SIL (`--arm`) | Executes the compiled Cortex-M33 callbacks and estimates runtime at the firmware's 32 MHz clock. |
| Physical SPEAR | Measures elapsed callback cycles with the board's DWT hardware counter when available. |

Read `timing.source`, `cycles`, `peak_cycles` and `overruns` for the tick and frame callbacks. The linker checks 640 KiB SRAM and 2032 KiB application flash. The simulator uses synthetic sensor and camera inputs. It estimates capture delays and network pacing. RF performance, analog behavior, cache stalls, DMA contention and real-time task scheduling require hardware measurement.

To calibrate on a dedicated board, build `examples/calibration` with `--target both`, program that exact image following the steps above, then run `python calibrate.py --board BOARD_IP --out build/timing.json`. Apply the resulting profile with `--profile build/timing.json`. The tool compares the median cycles for a fixed image-processing workload. Validate the result against your own workload on hardware.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `sdk.py` missing | Download a named SDK ZIP from Releases, extract it completely and enter its top-level folder. |
| Missing Python package | Install `requirements-arm.txt` with the same virtual environment used to run the demo. |
| Missing compiler | The prebuilt demo works without one. For native builds check `gcc` and `g++`. For board builds check `arm-none-eabi-gcc` or supply `--gcc` with its full path. |
| Port already in use | Pass another port, for example `--port 8877`, and use that port in the browser. |
| Wireless link unavailable on hardware | Confirm the edition, regional profile, network provisioning and route to the device. |
| Verification failed | Recheck the external checksum and extract a clean copy. Keep your changes in a separate application directory. |

## Distribution and support

The SDK is free to download. The packaged platform is supplied in compiled form. Read `NOTICES.md` and the included `licenses/` directory, and follow the applicable supplier and third-party terms for use and distribution. Checksums detect file changes and do not constitute a digital signature.

[Report an issue](https://github.com/DDNA-Engineering/Spear-SIL-public/issues/new) with the release version, host OS, Python version, edition, command and redacted output. Leave out proprietary source, device credentials and private network details.
