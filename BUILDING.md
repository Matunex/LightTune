# Building LightTune v1.0 RC1

## Verification status

A clean build of the main application was completed successfully on Ubuntu WSL on 2026-12-06 using the existing OpenOrbis and GoldHEN SDK installations, the local RC1 source files, embedded ELF/PRX headers, and SDK packaging modules. The result was a PKG with TITLE_ID `LCTL00001` and APP_VER `1.00`.

The rebuilt main application `eboot.bin` matched the original RC1 binary byte for byte (SHA-256 `c58994e0f23caea619538292387821203726e269c3d22399abab61be7eb1e246`). The regenerated PKG had a different hash, so a byte-identical package rebuild has not been established. Both embedded components were independently rebuilt with matching SHA-256 hashes, as documented below. The original hardware-tested release candidate remains the release artifact; see [SHA256SUMS.txt](SHA256SUMS.txt).

## Development dependencies

- OpenOrbis PS4 Toolchain and its packaging utilities.
- Clang, LLD, GNU Make, Python 3 and a compatible Linux or macOS build environment.
- GoldHEN Plugins SDK, including its built `libGoldHEN_Hook.a`.
- PS4 Payload SDK to rebuild the background service.

Observed source checkout revisions:

| Repository | Revision |
| --- | --- |
| OpenOrbis-PS4-Toolchain | `0a1aaf9dd4a92695538bdeb09fb056d06dd11725` |
| GoldHEN_Plugins_SDK | `bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7` |
| ps4-payload-dev/sdk | `908baf5b1ac3b48bac0bebf213753d65e25e3c77` |

These are observed checkout revisions, not verified identities of the separately installed binary toolchains.

## Main application

The project Makefile expects this directory layout:

```text
workspace/
  GoldHEN_Plugins_SDK/
  LightControl/
    Makefile
    LightControl/
      main.cpp
      ...
    sce_module/
      libc.prx
      libSceFios2.prx
    sce_sys/
      icon0.png
      about/right.sprx
```

With a compatible OpenOrbis installation, the SDK-provided packaging modules, and all required source and asset files in place:

```bash
export OO_PS4_TOOLCHAIN=/path/to/OpenOrbis/PS4Toolchain
export DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1
cd LightControl
make
```

The Makefile builds `IV0000-LCTL00001_00-LIGHTCONTROL0000.pkg`. Additional compatible host libraries may be necessary for the packaging tools.

## Background service (Stage 4F)

A separate clean rebuild on 2026-12-06 using the installed Payload SDK (`sdk-new`) and the recovered Stage 4F C source produced an ELF identical to the embedded release component (SHA-256 `d739147dc921237da4482a8cc3fd292d43c2a93519d7f4233d4bf503fab9f195`).

The verified compiler invocation used the SDK's `orbis-clang` with `-DLC_METRICS -O2 -Wall -Wextra`. The exact installed SDK binary provenance remains to be verified.

## Controller plugin (v0.99e18f)

A separate clean rebuild on 2026-12-06 using the original C source, the installed OpenOrbis toolchain and the GoldHEN SDK copy under ControllerTests produced a PRX identical to the embedded release component (SHA-256 `92b77451806711bcf3439f70cc78d8f572e51e1f72335e43bf2419ad90fbdd1e`).

All three application components now have independently verified matching binary hashes in the existing development environment. The exact provenance of the separately installed SDK binaries and controller-test SDK copy remains to be verified.

## Remaining verification

The corresponding-source distribution, including standalone component build recipes, original editable asset inputs where applicable, and exact runtime/source provenance, is still being prepared. These checks establish matching application component binaries in the existing environment, not yet a complete corresponding-source distribution or an independently reproducible package.
