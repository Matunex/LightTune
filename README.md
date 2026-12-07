<div align="center">

<img src="assets/banner.svg" alt="LightTune — Your console. Your colors." width="100%" />

# LightTune

Advanced lighting customization for PlayStation 4 consoles and DualShock 4 controllers.

![Version](https://img.shields.io/badge/version-1.0%20RC1-8c9fff)
![Platform](https://img.shields.io/badge/platform-PS4-333b4a)
![Status](https://img.shields.io/badge/status-release%20candidate-orange)

[Releases](https://github.com/Matunex/LightTune/releases) · [Report a bug](https://github.com/Matunex/LightTune/issues)

</div>

## Overview

<table>
<tr>
<td width="108" align="center" valign="middle"><img src="assets/icon.webp" alt="LightTune app icon" width="96" /></td>
<td valign="middle">LightTune brings console lighting and controller RGB customization together in a single controller-friendly homebrew interface. Choose a preset, fine-tune your own colors, preview changes and save your favorites.</td>
</tr>
</table>

## Features

- Model-specific console color palettes and custom blue, white and orange channel controls.
- DualShock 4 RGB color controls, presets, brightness and dynamic effects.
- Static, breathing, color cycle and random cycle effects, with additional modes depending on the device.
- Live visual previews of console and controller lighting.
- My Colors library: six saved colors each for PS4 FAT, PS4 Pro and DualShock 4.
- Background lighting support and configurable in-game controller lighting priorities.
- Automatic console model detection and manual profile selection.
- D-pad, analog stick and compatible touchpad navigation.
- Animated startup screen and persistent settings.

## Interface previews

| Console lighting | Controller lighting |
| :---: | :---: |
| [![Console lighting](assets/screenshots/console.jpg)](assets/screenshots/console.jpg) | [![Controller lighting](assets/screenshots/controller.jpg)](assets/screenshots/controller.jpg) |
| **My Colors** | **Startup screen** |
| [![My Colors](assets/screenshots/my-colors.jpg)](assets/screenshots/my-colors.jpg) | [![Startup screen](assets/screenshots/startup.jpg)](assets/screenshots/startup.jpg) |

*Development SDL2 desktop renders from earlier builds, not final PS4 hardware captures.* [Full-size previews](assets/screenshots/).

## Compatibility

| Device | RC1 status |
| --- | --- |
| PS4 FAT | Tested on a CUH-12xx unit |
| PS4 Pro | Tested on a CUH-70xx unit |
| PS4 Slim | Experimental detection / diagnostics; console LED control not confirmed |
| Original DualShock 4 V2 | Tested |
| Third-party DS4-compatible controller | Tested on one unit |
| Original DualShock 4 V1 | Not independently verified |
| PlayStation 5 / DualSense | Not supported in RC1 |

Testing on individual units does not establish support for every hardware revision or firmware. LightTune requires a compatible PS4 homebrew environment.

## Performance

In Minecraft testing on the FAT and Pro units, CPU and RAM readings and the reported 60 FPS were unchanged between the baseline and tested lighting modes, including concurrent console and controller color cycles. These are sample measurements, not a guarantee of zero overhead across all games.

## Getting started

The first public release is being prepared. Once available, the release page will contain the package and required accompanying files. See the [installation guide](INSTALLATION.md), [RC1 release notes](RELEASE-NOTES.md) and [SHA256 checksum](SHA256SUMS.txt) for details.

## Known limitations

- Slim console lighting is not yet supported as a confirmed feature.
- Unknown console models remain in a safe read-only profile until a verified manual profile is selected.
- Games can override controller colors; behavior depends on the selected priority and game.
- Persistent controller RGB in the PS4 Home Menu is not confirmed.
- RC1 focuses on one controller.

See [Known Issues](KNOWN-ISSUES.md) for additional details and [Changelog](CHANGELOG.md) for release changes.

## Roadmap

- **RC2:** expanded controller support, compatibility improvements and fixes.
- **RC3:** localization and community translations.
- **1.0:** stability, usability and final polish.

Future features are proposals, not release commitments.

## Feedback

Please include your console model, firmware, controller model, reproduction steps and relevant LightTune logs when reporting a problem. Remove personal information from logs before sharing.

## Credits & licensing

Developed by Matunex. Built using OpenOrbis and SDL2, with GoldHEN integration. Third-party components retain their respective licenses. The original LightTune code is licensed under [GPL-3.0](LICENSE). See [RC1 source and licensing information](RELEASE-SOURCE.md) for the corresponding source asset, dependency references and third-party notices.

**Special thanks to Emilis67** for lending a PS4 FAT console for LightTune development and hardware compatibility testing.

LightTune is an independent homebrew project and is not affiliated with Sony Interactive Entertainment.
