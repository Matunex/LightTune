# Installing LightTune — v1.0 RC1

LightTune is a release candidate for PlayStation 4. A compatible, already configured PS4 homebrew environment is required. RC1 was tested on individual FAT and Pro consoles; compatibility with all firmware and hardware revisions is not established.

## 1. Download and verify

Once the official prerelease is published, download `LightTune-v1.0-RC1.pkg` and `SHA256SUMS.txt` from the [Releases page](https://github.com/Matunex/LightTune/releases).

On Windows PowerShell, from the download directory:

```powershell
Get-FileHash .\LightTune-v1.0-RC1.pkg -Algorithm SHA256
```

On Linux or WSL:

```bash
sha256sum -c SHA256SUMS.txt
```

Compare the result with [SHA256SUMS.txt](SHA256SUMS.txt). Do not install a package with a different checksum.

## 2. Install and launch

1. Copy the verified PKG to your USB storage device or use your existing homebrew package installation workflow.
2. Install the package using your configured PS4 homebrew environment's package installer.
3. Launch LightTune from the PS4 home screen.
4. Check the detected console family before changing console lighting. Keep unknown models and Slim console lighting in the read-only/diagnostic profile.

RC1 focuses on a single controller. An original DualShock 4 V2 and one third-party DS4-compatible controller were tested; V1 and other models remain unverified.

## 3. First use

Try a static color before enabling dynamic effects or background lighting. Use the model-specific controls and the built-in color preview. Controller color behavior in games depends on the selected priority and game.

If a feature causes repeated freezes or instability, stop using that feature and report it. See [Known Issues](KNOWN-ISSUES.md) and [Community Testing](TESTING.md).

## 4. Feedback

Use the [issue templates](https://github.com/Matunex/LightTune/issues/new/choose). Include the application version, console model (not serial number), firmware, controller revision and steps to reproduce the issue. Remove personal information from any logs and screenshots.

**Release availability:** The package is not published yet. This guide describes the planned RC1 installation workflow.
