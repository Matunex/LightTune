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

## OpenOrbis v0.5.4 dependency build evidence

The published v0.5.4 tag points to b458dfd, distinct from the local source checkout 0a1aaf9. Its [build workflow](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/v0.5.4/.github/workflows/toolchain.yml) checks out musl without pinning a revision, imports the latest SDL-PS4 and llvm-project release archives, and merges compiler-rt builtins into libc.a. Consequently the compiler matrix label alone is insufficient to identify the linked libc, libc++ or SDL source revisions. Candidate upstream source releases: [SDL-PS4 v1.0](https://github.com/OpenOrbis/SDL-PS4/tree/v1.0), [LLVM fork v1.2](https://github.com/OpenOrbis/llvm-project/tree/v1.2). These are candidates, not verified binary matches. Include compiler-rt notices if its code is present. The [module and CRT source notes](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/v0.5.4/src/README.md) identify musl as the application CRT provider and the SDK repository as the source for the empty module stubs.

GPLv3 section 6(d) permits corresponding-source access on a different server with clear directions and equivalent access; the distributor remains responsible for ensuring availability. See https://www.gnu.org/licenses/gpl-3.0.html. This does not resolve the unpinned revisions above. The existing private release draft remains unpublished.

## License file verification (2026-12-06)

Compared the actual license files in the private source draft archive with upstream Git blob SHA-1 identifiers. Exact matches:

| File | Upstream reference | Git blob SHA-1 |
| --- | --- | --- |
| GoldHEN-LICENSE.txt | GoldHEN SDK bcea3c7 | 2cfe87bee2941af7b3bb82b2bb492f5f1e29757c |
| OpenOrbis-LICENSE.txt | OpenOrbis v0.5.4 | f288702d2fa16d3cdf0035b15a9fcbc552cd88e7 |
| SDL2-LICENSE.txt | SDL-PS4 v1.0 | 1a5e2b643bda3bc3cfbca576c013ddeace1ffa5c |
| libcxx-LICENSE.txt | llvm-project v1.2 | e159d283443f92ac78b964d2bccebe8f95d5d445 |
| musl-COPYRIGHT.txt | OpenOrbis/musl master as retrieved on 2026-12-06 | e6472371462f7ce7c23a2d477dbb14445aecbf77 |

Added the upstream v1.2 license texts for [libc++abi](licenses/libcxxabi-LICENSE.txt), [libunwind](licenses/libunwind-LICENSE.txt) and [compiler-rt](licenses/compiler-rt-LICENSE.txt) to the private repository as a precaution. These texts contain Apache-2.0 with LLVM exceptions and legacy notices. They are verified upstream copies, not proof that every corresponding runtime was linked or came from that exact version. The Payload SDK README and CRT at the recorded checkout confirm GPLv3-or-later with file-specific exceptions, including BSD headers. The Inter font license is present in the archive; exact font provenance remains unverified.

The original PKG independently matches the recorded SHA-256. Remaining practical evidence needed: identify the actual installed runtime source revisions and confirm the preferred editable asset inputs or their provenance. The installed SDK archive was not supplied to this review, and the local build environment is inaccessible. No public release has been authorized by this audit.

## Exact SDK archive confirmation

The supplied sdk.tar.gz matches the [official OpenOrbis v0.5.4 LLVM 18 release asset](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/releases/expanded_assets/v0.5.4), SHA-256 `3c7cd5bb593ca74fa1c13fd59f3938dc0fc07985167f7275063019e63abe4526`. The three packaged modules exactly match the archive; their accompanying source/build files and the three additional LLVM notices have been included in the updated private source review ZIP. SDK header markers are SDL 2.0.9 and libc++ 11000; compiler object metadata indicates Clang 10, 11 and 18.1.4 as appropriate. The precise upstream runtime commits cannot be inferred from those compiler versions. Remaining limits are the original editable assets/font generation inputs and correspondence of the separate Payload and controller-test GoldHEN SDK installations. The source review archive is not a final redistribution clearance.

## Combined GoldHEN and Payload SDK source review

The supplied OpenOrbis archive is not a copy of the other two SDKs. The developer's saved terminal transcript identifies the Payload SDK source checkout at `PayloadSDK/sdk-source` as commit `908baf5b1ac3b48bac0bebf213753d65e25e3c77`; the installed service toolchain is separately located at `PayloadSDK/sdk-new`. The [pinned Payload SDK source](https://github.com/ps4-payload-dev/sdk/tree/908baf5b1ac3b48bac0bebf213753d65e25e3c77) README declares GPLv3-or-later by default, BSD terms for FreeBSD headers and file-specific exceptions. Its root, CRT, libc and libufs Makefiles were inspected and carry GPLv3-or-later notices. The GPLv3 text is already present in the release source. The root LICENSE and COPYING paths could not be retrieved at this revision; this does not change the stated licensing.

The [pinned GoldHEN SDK source](https://github.com/GoldHEN/GoldHEN_Plugins_SDK/tree/bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7) LICENSE is MIT and matches the archived copy (Git blob 2cfe87bee2941af7b3bb82b2bb492f5f1e29757c). Its Makefile confirms the static library and separate CRT object are built from SDK sources. The CRT credits Specter and SiSTRo. The SDK also contains HDE64 with a separate Vyacheslav Patkov copyright notice; whether that object is included in the shipped executable is not established by the source-level review. Preserve applicable individual notices. The controller plugin used a separate checkout under ControllerTests; its exact revision is not established.

The two upstream source trees and licensing declarations are now reviewed together. Local correspondence remains unverified because the supplied SDK tarball contains neither local GoldHEN nor Payload SDK installations. No repeat application build is needed for this particular check. One combined archive of the relevant local SDK directories (including their revision metadata and local modifications, if any) would allow review of both together. The original editable vector and font-generation inputs remain a separate unresolved issue. The private release draft and tested PKG remain unchanged.

## Local SDK source snapshots supplied

See [SDK-REVIEW-RESULTS.md](SDK-REVIEW-RESULTS.md) for the combined archive audit, confirmed checkout revisions, ten matching upstream file hashes, and remaining correspondence limits. This supersedes earlier statements that both root source checkouts were unavailable. The binary release remains private.


## Maintainer clarification: shared GoldHEN SDK

On 2026-12-06 the maintainer confirmed that the two GoldHEN SDK directories were consolidated into the root `GoldHEN_Plugins_SDK` checkout. The missing `ControllerTests/GoldHEN_Plugins_SDK` directory is therefore expected, not a request for a second source snapshot. The archived controller build script retains the historical path. For future builds point `GOLDHEN_SDK` at the shared checkout. The supplied shared source revision is `bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7`. This clarification supersedes earlier duplicate-checkout requests; it is maintainer testimony, not an independent binary-to-source verification of the historical CRT object. Other outstanding source correspondence questions are unchanged.


## Payload SDK local runtime comparison — 2026-12-07

The maintainer ran a read-only `cmp -s` comparison of `PayloadSDK/sdk-source/crt/crt1.o` against `PayloadSDK/sdk-new/target/lib/crt1.o`, and of `PayloadSDK/sdk-source/libc/libc.a` against `PayloadSDK/sdk-new/target/lib/libc.a`. Both returned MATCH. This is direct evidence of byte-for-byte equality of these two local build artifacts and installed copies. Together with the previously captured clean source checkout and source snapshot, it strengthens the corresponding-source evidence. It is not a fresh independent rebuild or a comparison of every SDK library. Earlier statements that these two installed files had not been compared are superseded. No further comparison of these same two files is requested. The original PKG is unchanged.

## Additional dependency provenance — 2026-12-07

See [DEPENDENCY-SOURCES.md](DEPENDENCY-SOURCES.md) for eight exact archive-to-upstream header comparisons, the candidate musl revision, SDL and LLVM references, and the differing libc++ configuration header. The document also distinguishes the GPL preferred-form requirement from any specific graphics file format and records separate OFL terms. No change to the binary or draft was made.


## Maintainer artwork clarification — 2026-12-07

The maintainer states that the LightTune artwork was created for this project with ChatGPT assistance, based on the maintainer's own design ideas, rather than downloaded from external image sources. This is the maintainer's provenance statement, not an independent rights audit. Under the [OpenAI Europe Terms of Use](https://openai.com/policies/eu-terms-of-use/), as between the user and OpenAI and to the extent permitted by applicable law, the user owns the output. This does not guarantee copyright protection, exclusivity or absence of third-party rights, including marks. The separately licensed Inter-derived font data remains subject to applicable OFL terms. The recovered editable raster assets and conversion tools are already supplied in the consolidated source bundle; GPLv3 does not require inventing nonexistent original vector files. If any original editable project files or generation scripts actually exist and constitute the preferred form for modification, retain and supply them as applicable. Artwork acquisition is no longer an unidentified external-source issue on the maintainer's account. Residual runtime correspondence and any applicable third-party rights remain subject to review. The binary and release draft have not been changed.
