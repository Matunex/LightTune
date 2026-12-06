# Known limitations — v1.0 RC1

- **PS4 Slim:** console lighting is read-only/diagnostic; calibration and model detection still need physical testing.
- **Auto detection:** only known SoC identifiers are classified; unrecognized hardware remains read-only. FAT/Pro testing does not establish support for all CUH revisions or firmware versions.
- **Controller lighting:** persistence in the PS4 system home menu is not guaranteed. Game Priority permits game LED commands to overwrite a color. LightTune Priority refreshes the selected effect and may conflict with games that also control the LED. Game Default does not force a reset command.
- **Controllers:** original DS4 V2 and a third-party controller were tested; DS4 V1 and multiple-controller control remain unverified or outside RC1 scope. The controller's hardware may quantize brightness changes. Touchpad navigation may vary.
- **Preview:** console mixed colors are approximations; physical LEDs can look different. Saved-color slots store colors, not complete effect profiles.
- **Performance:** startup is slower on the tested FAT than Pro. Minecraft measurements cover only the tested conditions.
- **Diagnostics:** some legacy file names and internal service/plugin labels remain intentionally unchanged for compatibility. Diagnostics may contain development identifiers (for example `LT5D MODEL`).
