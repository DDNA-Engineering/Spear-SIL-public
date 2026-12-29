<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://kform.com/kform-logo-inverse.png">
  <img src="https://kform.com/kform-logo.png" width="180" alt="Kform">
</picture>

# Kform SPEAR developer wiki

Use the SPEAR software development kit (SDK) to build C11 or C++17 applications for the STM32H563 PCBA V02. The software-in-the-loop simulator (SIL) runs a virtual board on Windows or Linux x86-64. You can take a photo, inspect sensor readings and build an app before connecting hardware.

## Choose a kit

Get the [SDK ZIP and matching SHA-256 file](https://ddna-engineering.github.io/Spear-SIL-public/#downloads). Both kits simulate Ethernet and Wi-Fi HaLow. Pick **Ethernet only** for a wired board or **Ethernet + Wi-Fi HaLow** to build for a board with both interfaces. The GitHub source archives contain the public documentation and website. The named SDK ZIPs include the executable platform.

## Take your first photo

1. Follow the checksum and setup commands for [Windows PowerShell](https://github.com/DDNA-Engineering/Spear-SIL-public#windows-powershell) or [Linux](https://github.com/DDNA-Engineering/Spear-SIL-public#linux). Use 64-bit Python 3.11 or newer. The prebuilt demo needs no compiler.
2. In the extracted folder containing `sdk.py`, run the following commands with your Python virtual environment active. Skip this block if the setup commands already started the simulator.

   ```sh
   python sdk.py verify
   python -m pip install -r requirements-arm.txt
   python spear.py --arm --halow --port 8766
   ```

3. Refresh [app status](http://127.0.0.1:8766/api/app/status). Check that `name` is `motion`, `running` is true and `frames` increases.
4. Enter `motion 0 0 1000 45000 0 0` in the running simulator. Wait a second, then enter `motion 0 0 1000 0 0 0` to stop rotating.
5. Open **SD card** in the [dashboard](http://127.0.0.1:8766/). On a fresh board, expect one JPEG, `saved` equal to 1 and its filename in `last_photo`. The example responds to rotation. Wait five seconds after a save before triggering it again.
6. Type `quit` to exit. To retain photos and settings, include `--state build/board-1` at launch on every run you want to keep.

## What’s in the ZIP

| Where to look | What you can do |
| --- | --- |
| `README.md`, `sdk/README.md`, `sdk/include/spear.h` | Install the kit, read the application guide and check callback signatures. |
| `sdk.py`, `spear.py`, `requirements-arm.txt` | Verify the kit, build projects, launch the simulator and install Arm dependencies. |
| `examples/telemetry/app.c`, `examples/motion/app.cpp` | Read sensor values in C or save camera frames in C++. |
| `examples/calibration/app.c`, `calibrate.py` | Compare estimated callback timing with measurements from a board. |
| `platform/` | Find the Windows and Linux runtimes, the prelinked demo in `demo/` and the compiled libraries and linker script in `board/`. |
| `manifest.json`, `NOTICES.md`, `licenses/` | Check distributed file hashes and review component terms. |

## Build a telemetry app

Stop the demo. Install GCC and G++ on your PATH. Use MinGW-w64 UCRT on Windows or GCC/G++ with glibc on Linux. From the SDK folder with your virtual environment active, run

```sh
python sdk.py init my-app
python sdk.py build my-app
python spear.py --app build/apps/my-app --port 8766
```

Enter `battery 3650` in the simulator. Refresh [app status](http://127.0.0.1:8766/api/app/status) and look for `name` equal to `telemetry` and `metrics.battery_mv` near 3650. This starter only reads sensors, so its frame count can stay at zero. Type `quit`, edit `my-app/app.c`, then repeat the build and launch commands. For a C++ project, use `python sdk.py init camera-app --example motion` and substitute `camera-app` for `my-app` in both commands.

## Reference

- [Simulator controls](https://github.com/DDNA-Engineering/Spear-SIL-public#simulator-controls) cover motion, power readings and camera faults.
- [Application API](https://github.com/DDNA-Engineering/Spear-SIL-public#application-api) covers sensor snapshots, JPEG callbacks, storage and metrics.
- [Networking](https://github.com/DDNA-Engineering/Spear-SIL-public#networking) explains interface switching and application status.
- [Simulation and timing](https://github.com/DDNA-Engineering/Spear-SIL-public#simulation-and-timing) explains the limitations of synthetic camera data and estimated Arm cycles.
- [Board deployment](https://github.com/DDNA-Engineering/Spear-SIL-public#deploy-to-spear) covers the Arm toolchain, ST-LINK dry run and radio setup. Programming replaces the board firmware.
- [Troubleshooting](https://github.com/DDNA-Engineering/Spear-SIL-public#troubleshooting) covers missing dependencies, failed verification and port conflicts.
