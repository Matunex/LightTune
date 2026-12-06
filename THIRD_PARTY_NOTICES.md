# LightTune v1.0 RC1 — third-party notices

**Pre-publication review: not a final redistribution clearance.**

The project maintainer has selected GNU GPL v3 for the planned release of LightTune's original code. Third-party components retain their applicable licenses.

| Component | License information | Source |
| --- | --- | --- |
| OpenOrbis PS4 Toolchain and packaged modules | GPL-3.0 project license; component terms must be checked | https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain |
| GoldHEN Plugins SDK | MIT; additional component notices may apply | https://github.com/GoldHEN/GoldHEN_Plugins_SDK |
| SDL2 PS4 port | zlib; installed header version 2.0.9 | https://github.com/OpenOrbis/SDL-PS4 |
| musl | MIT and additional notices | https://github.com/OpenOrbis/musl |
| LLVM libc++ | Applicable LLVM and legacy notices; installed header marker 11000 | https://github.com/OpenOrbis/llvm-project |
| Inter | SIL OFL 1.1 | https://github.com/rsms/inter |
| PS4 Payload SDK | GPL-3.0-or-later by default, with file-specific terms | https://github.com/ps4-payload-dev/sdk |

Six license texts have been collected in the private source preparation archive. See [BUILDING.md](BUILDING.md) for observed SDK checkout revisions and verified component hashes. The corresponding source for the installed SDK runtime binaries, complete notices (including any additional linked components), and original editable asset/font inputs where applicable still require verification. The observed checkouts are not yet proven to correspond to the installed binaries.

The original RC1 package has not been published. General GPL guidance: https://www.gnu.org/licenses/gpl-faq.html.

## Additional provenance review

The historical development notes identify OpenOrbis v0.5.4 (LLVM 18 distribution) as the installed toolchain and a local source build of PS4 Payload SDK into `sdk-new`. See [OpenOrbis v0.5.4](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/releases/tag/v0.5.4), [OpenOrbis source documentation](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/tree/master/src), and the [Payload SDK checkout](https://github.com/ps4-payload-dev/sdk/tree/908baf5b1ac3b48bac0bebf213753d65e25e3c77). The OpenOrbis documentation distinguishes the musl application CRT from its PRX-specific CRT. These records narrow the likely provenance but do not prove the exact versions of all linked code. Check libc++ ABI and unwinder notices if those components were linked.

The original uploaded RC1 PKG was independently checked against the recorded SHA-256, and the uploaded source draft archive passed its ZIP integrity test. GNU GPL corresponding source does not require byte-identical builds; see the [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html). The source correspondence and notices remain under review. No further component hash tests are requested.
