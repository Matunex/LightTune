# RC1 dependency source references — 2026-12-07

This document supplements the existing RC1 source archive and supersedes its earlier statements that the installed Payload SDK runtime had not been compared.

| Dependency | Source reference | Evidence |
| --- | --- | --- |
| OpenOrbis toolchain and module stubs | [v0.5.4](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/tree/v0.5.4) | Original LLVM 18 SDK archive SHA-256 matched official release; module sources supplied in the source archive. |
| musl | [779f95174b44d39e6a8a788b36289cf4768944a9](https://github.com/OpenOrbis/musl/tree/779f95174b44d39e6a8a788b36289cf4768944a9) | Candidate based on SDK object timestamps (2025-02-17), upstream history (last preceding commit 2023-07-07; next changes October 2025) and four exact header blob matches. COPYRIGHT also matches. |
| SDL-PS4 | [v1.0](https://github.com/OpenOrbis/SDL-PS4/tree/v1.0) | Three exact header matches. |
| LLVM runtime fork | [v1.2](https://github.com/OpenOrbis/llvm-project/tree/v1.2) | vector header matches, both versions identify libc++ 11000. Installed __config differs from repository copy; exact source for all runtime objects is not independently established. |
| GoldHEN Plugin SDK | [bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7](https://github.com/GoldHEN/GoldHEN_Plugins_SDK/tree/bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7) | Shared local source snapshot included. |
| PS4 Payload SDK | [908baf5b1ac3b48bac0bebf213753d65e25e3c77](https://github.com/ps4-payload-dev/sdk/tree/908baf5b1ac3b48bac0bebf213753d65e25e3c77) | Local source snapshot and clean checkout record supplied; installed crt1.o and libc.a match source-tree build outputs according to maintainer comparison. |

## Direct archive-to-upstream Git blob SHA-1 comparisons

- musl dirent.h: 650ecf646ad71c6baf127e328e66ec199ad99ee2
- musl netinet/in.h: ca22ab0a94b9da4890d4a832c0a4090426edc3f9
- musl fcntl.h: b664cdc441c169ba21d38697746726b5a7a6f136
- musl sys/socket.h: 2d8210831f95ed1e06230244ea77e9430c840f13
- SDL.h: 88dce0c03e263ffa83292a20bb9bc462c05f5222
- SDL_version.h: 2322fc3a54881c1d2f71e9c866b8370474942cd9
- SDL_video.h: 352afd436d897c164119dfe49dcb24d71640fd96
- libc++ vector: 1007beeaafd033ff8064e174a3a7e2ec3f2825fb

All eight match. The upstream libc++ __config blob 08c2daeb7ff46a584df3f0a14c2bc7d118d6ad66 differs from the installed blob 0eff7be733ae3b12af06c8c6fb4dd4b96759a810. Do not describe that comparison as a match. Header comparisons and timestamps are provenance evidence, not proof of exact object-code correspondence. The original source archive contains the license notices.

## Asset and licensing scope

The GPLv3 preferred-form requirement does not mandate SVG specifically. Raster assets can be preferred editable source if that is how they were authored or maintained; if original editable project files or scripts are needed to modify the work, supply them. Confirm the origin and redistribution permission of artwork, including the package icon. Inter-derived font data should retain its OFL license and attribution separately from GPL application code. The OFL permits bundling fonts in programs and does not require the entire application to use OFL. Keep any applicable reserved-name restrictions. See https://openfontlicense.org/ofl-faq/ and https://www.gnu.org/licenses/gpl-faq.html. Recovered PNGs are not evidence of original authorship or permission. 

No new console rebuild or checksum repetition is required for these findings. The release remains private pending resolution of the residual corresponding-source and artwork rights questions. This is a technical evidence record, not legal clearance.


## Maintainer artwork clarification — 2026-12-07

The maintainer states that the LightTune artwork was created for this project with ChatGPT assistance, based on the maintainer's own design ideas, rather than downloaded from external image sources. This is the maintainer's provenance statement, not an independent rights audit. Under the [OpenAI Europe Terms of Use](https://openai.com/policies/eu-terms-of-use/), as between the user and OpenAI and to the extent permitted by applicable law, the user owns the output. This does not guarantee copyright protection, exclusivity or absence of third-party rights, including marks. The separately licensed Inter-derived font data remains subject to applicable OFL terms. The recovered editable raster assets and conversion tools are already supplied in the consolidated source bundle; GPLv3 does not require inventing nonexistent original vector files. If any original editable project files or generation scripts actually exist and constitute the preferred form for modification, retain and supply them as applicable. Artwork acquisition is no longer an unidentified external-source issue on the maintainer's account. Residual runtime correspondence and any applicable third-party rights remain subject to review. The binary and release draft have not been changed.


## LLVM configuration discrepancy resolved — 2026-12-07

The installed libc++ __config file from the supplied official OpenOrbis v0.5.4 LLVM 18 SDK was examined directly. It is 53,713 bytes. The first 1,429 bytes are a generated _LIBCPP_CONFIG_SITE block; the remaining 52,284 bytes have Git blob SHA-1 08c2daeb7ff46a584df3f0a14c2bc7d118d6ad66, exactly matching OpenOrbis/llvm-project v1.2 libcxx/include/__config. The entire installed file has blob SHA-1 0eff7be733ae3b12af06c8c6fb4dd4b96759a810. The upstream [configuration template](https://github.com/OpenOrbis/llvm-project/blob/v1.2/libcxx/include/__config_site.in) and [build workflow](https://github.com/OpenOrbis/llvm-project/blob/v1.2/.github/workflows/libcxx.yml) explain the generated musl configuration and describe building compiler-rt, libc++abi, libunwind and libc++, including merging the latter three archives. The prior header mismatch is therefore explained, not an unexplained difference in the original header. The workflow does not pin every external dependency, and no independent object-by-object runtime reconstruction has been performed. The v1.2 release asset could not be retrieved for direct binary comparison. The relevant license notices are already included in the maintainer source bundle. No additional checksum or console test is needed to resolve this header question.

The original RC1 PKG SHA-256 was rechecked successfully. This closes the configuration discrepancy as a technical issue; it does not certify complete GPL corresponding source or eliminate applicable third-party rights obligations. The maintainer should use the current evidence rather than treating older draft observations as new failures. See GPLv3 section 1 and section 6 for the actual source and distribution obligations. No release or visibility change was made.
