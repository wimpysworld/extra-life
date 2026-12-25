<h1 align="center">
  <img src="assets/logo.svg" alt="Extra Life Logo" width="256" />
  <br />
  Extra Life
</h1>

<p align="center"><b>Give Classic Games Extra Life on Modern Hardware 🕹️</b></p>

[Extra Life](https://extralife.wimpys.world) is a clean, uncluttered operating system for a game console that gets you to your classic games fast. Turn a spare personal computer (PC), single-board computer, or handheld into a dedicated game console with a simple menu that you control with a gamepad.

## Download and Device Finder

Pick the image for your device, write the image to a Secure Digital (SD) card or Universal Serial Bus (USB) drive, and start your games:

- [Find Your Device and Download on the Extra Life Website](https://extralife.wimpys.world/devices.html)
- [Browse Latest Downloads on GitHub Releases](https://github.com/wimpysworld/extra-life/releases)

## Why Extra Life

- **Built like a console**: Turn on your device and pick a game with your controller. Wi-Fi, Bluetooth controllers, audio, and display settings work straight from the controller menu.
- **Ready to play out of the box**: Over 40 classic consoles, handhelds, and arcade systems are pre-configured. You do not need to download emulator cores or configure complex menus.
- **Install once, updates itself**: Download over-the-air updates straight from the settings menu. Each update keeps an automatic backup of the previous version for safe recovery.
- **Copy games your way**: Copy game files onto the SD card or USB drive, or turn on file sharing over Wi-Fi in the settings menu. On Wi-Fi, `Extra Life` appears as a shared network folder in Windows File Explorer (`\\extra-life\Retro`), macOS Finder (`smb://extra-life.local/Retro`), and Linux file managers. You can also enable Secure Shell (SSH) if you prefer command-line transfers.

## Supported Devices and Game Systems

Check compatibility for your hardware and systems before you install:

- **Supported Devices**: Browse the [Interactive Device Finder](https://extralife.wimpys.world/devices.html) or read the [Supported Hardware Wiki](https://github.com/wimpysworld/extra-life/wiki/Supported-Hardware).
- **Supported Game Systems**: Explore the [Emulated Systems Overview](https://extralife.wimpys.world/#systems) or check the [Supported Systems Wiki](https://github.com/wimpysworld/extra-life/wiki/Supported-Systems).

## Documentation and Contributing

Read the [Extra Life Wiki](https://github.com/wimpysworld/extra-life/wiki) for player guides, folder layouts, and setup instructions. Contributors who want to build images or run the local virtual machine for development can read the [Architecture Guide](https://github.com/wimpysworld/extra-life/wiki/Architecture) and the [Developer Guide](https://github.com/wimpysworld/extra-life/wiki/Development).

For a local build of all discovered appliance families, use Determinate Nix and run:

```bash
just build-world
# Optional custom log directory:
just build-world /tmp/extra-life-build-logs
```

The recipe builds families sequentially through `build-family`. Each family build includes the kernel, initrd, `toplevel` system closure, and all exposed disk images for that family and its devices. It does not build ISO images or over-the-air (OTA) bundles, publish or upload artefacts, or create tags.

Each run creates a unique `run.*` directory under `dist/build-world` or the custom log directory. The directory contains `discovery.log`, per-family `<family>.log` files, and `summary.tsv` with each family's status, exit code, and log path. After a family error, the recipe continues with the remaining families, then exits with a non-zero status.

Provide native `x86_64-linux` and `aarch64-linux` builders, or configured emulation for those Linux systems. The recipe does not configure builders or use cross-compilation. On macOS, configure Linux builders before you run it.
