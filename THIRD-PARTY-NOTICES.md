# Third-party components and licensing

This is a preliminary dependency review for v1.0 RC1, not a declaration that all release artifacts have been cleared for redistribution. The exact build inputs and corresponding source must be checked before publishing the package.

| Component | Upstream license / reference | Notes |
| --- | --- | --- |
| OpenOrbis PS4 Toolchain | [GPL-3.0](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/master/LICENSE) | Build tools, sample files, CRT and library stubs; check individual components and exact revision. |
| SDL2 / PS4 port | [zlib](https://www.libsdl.org/license.php), [OpenOrbis SDL-PS4](https://github.com/OpenOrbis/SDL-PS4) | Verify the actual linked PS4 port and any additional notices. |
| GoldHEN Plugins SDK | [MIT](https://github.com/GoldHEN/GoldHEN_Plugins_SDK/blob/main/LICENSE) | Preserve copyright and permission notice in redistributed applicable components. |
| Inter | [OFL-1.1](https://github.com/rsms/inter/blob/master/LICENSE.txt) | The UI uses a rasterized glyph atlas. Retain the applicable font notices. |
| OpenOrbis musl / libc++ | [musl fork](https://github.com/OpenOrbis/musl), [LLVM fork](https://github.com/OpenOrbis/llvm-project) | Check the exact linked library versions and their notices. |
| Background service payload SDK | Pending verification | Verify the SDK revision, license and any statically linked components. |

## Release verification

- Confirm the provenance of `sce_module/libc.prx`, `sce_module/libSceFios2.prx` and `sce_sys/about/right.sprx`. OpenOrbis provides replacement modules; do not assume similarly named files are redistributable.
- Review the embedded background ELF and controller PRX, including their corresponding source, SDK dependencies and build instructions.
- Retain applicable third-party copyright and license texts. Fulfill any corresponding-source obligations for distributed covered code.
- Confirm the license for LightTune's own code before publishing. No new license is granted by this notice.
- Publish only reviewed files. Do not upload proprietary system modules, private logs, credentials or entire SDK directories.

LightTune is independent of Sony Interactive Entertainment and the upstream projects listed above.
