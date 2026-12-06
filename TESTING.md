# Community testing — LightTune v1.0 RC1

RC1 is a public-testing candidate, not a guarantee of compatibility with every hardware or firmware revision.

## Record your setup

Record the LightTune version, PS4 family and CUH model number (not serial number), system firmware, homebrew environment version, controller revision, and USB or Bluetooth connection. Note whether console model detection uses Auto or Manual.

## Suggested checks

| Area | Check |
| --- | --- |
| Startup | Correct model label, animation and successful transition to the menu |
| Navigation | D-pad, analog sticks, and compatible touchpad input |
| Console | On confirmed FAT/Pro hardware, test presets, custom channels, brightness, effects, duration and restore |
| Controller | Test presets, custom RGB, brightness, effects, live preview and priority modes |
| My Colors | Save, rename, replace, delete and apply a color; confirm the page remains selected |
| Persistence | Restart LightTune and confirm saved settings and colors |
| Background | Verify background lighting starts/stops correctly, including notifications |
| Performance | Compare the same game and scene with background lighting disabled and enabled; record CPU, RAM and FPS if available |

## Slim and unknown models

Slim console lighting is experimental and read-only in RC1. Record the detected model and diagnostic results only; do not select a different console profile to force LED writes. Controller lighting can be tested separately. Unknown hardware should remain in a safe read-only profile.

## Reporting

Open a [bug report](https://github.com/Matunex/LightTune/issues/new/choose) with exact reproduction steps, expected and actual behavior, and relevant sanitized logs. Legacy log filenames may still include LightControl. Remove serial numbers, account IDs, IP addresses, credentials and other private information. Stop testing a feature if it causes repeated freezes or instability.

See [known issues](KNOWN-ISSUES.md) before reporting. Test results are useful even when a feature works.
