# RC1 maintainer handoff — 2026-12-06

**Technical review concluded on the available evidence. Public binary release not cleared.**

The tested original RC1 PKG is unchanged and its SHA-256 was rechecked successfully. No new console tests or builds were performed. The original C/C++ program files and third-party source snapshot remain unchanged. The two GoldHEN directories were merged, as confirmed by the maintainer; no second checkout is requested.

A single private maintainer bundle has been prepared: LightTune-v1.0-RC1-maintainer-bundle.zip (4,088,969 bytes; SHA-256 d12c7a01c763ac131a734e6a41c4437669134842083b2ddb27f04f981a21a603). It contains the existing source archive, both SDK source snapshots, nine recovered UI PNGs, three font atlas PNGs and metadata, conversion utilities, licenses and consolidated review notes. ZIP integrity and the round-trip of all UI and font data were verified. Sixty original app/component/third-party entries were compared byte-for-byte and remained unchanged.

## Release decision

The remaining uncertainty concerns exact linked OpenOrbis runtime source provenance, correspondence between the installed Payload SDK runtime and the supplied source checkout, and original editable asset/font inputs. The recovered raster editing tools do not establish original input provenance. See SDK-REVIEW-RESULTS.md and THIRD_PARTY_NOTICES.md. Identical binary hashes are not required by GPLv3, but applicable corresponding source is required; see https://www.gnu.org/licenses/gpl-faq.html. This review is not legal clearance.

Keep the private release draft unchanged. No more repetitive checksum checks, full SDK uploads or console tests are requested. The consolidated bundle is an optional replacement for the two private review assets, not an instruction to publish. The existing binary remains the tested RC1.


## Payload SDK local runtime comparison — 2026-12-07

The maintainer ran a read-only `cmp -s` comparison of `PayloadSDK/sdk-source/crt/crt1.o` against `PayloadSDK/sdk-new/target/lib/crt1.o`, and of `PayloadSDK/sdk-source/libc/libc.a` against `PayloadSDK/sdk-new/target/lib/libc.a`. Both returned MATCH. This is direct evidence of byte-for-byte equality of these two local build artifacts and installed copies. Together with the previously captured clean source checkout and source snapshot, it strengthens the corresponding-source evidence. It is not a fresh independent rebuild or a comparison of every SDK library. Earlier statements that these two installed files had not been compared are superseded. No further comparison of these same two files is requested. The original PKG is unchanged.


## LLVM configuration discrepancy resolved — 2026-12-07

The installed libc++ __config file from the supplied official OpenOrbis v0.5.4 LLVM 18 SDK was examined directly. It is 53,713 bytes. The first 1,429 bytes are a generated _LIBCPP_CONFIG_SITE block; the remaining 52,284 bytes have Git blob SHA-1 08c2daeb7ff46a584df3f0a14c2bc7d118d6ad66, exactly matching OpenOrbis/llvm-project v1.2 libcxx/include/__config. The entire installed file has blob SHA-1 0eff7be733ae3b12af06c8c6fb4dd4b96759a810. The upstream [configuration template](https://github.com/OpenOrbis/llvm-project/blob/v1.2/libcxx/include/__config_site.in) and [build workflow](https://github.com/OpenOrbis/llvm-project/blob/v1.2/.github/workflows/libcxx.yml) explain the generated musl configuration and describe building compiler-rt, libc++abi, libunwind and libc++, including merging the latter three archives. The prior header mismatch is therefore explained, not an unexplained difference in the original header. The workflow does not pin every external dependency, and no independent object-by-object runtime reconstruction has been performed. The v1.2 release asset could not be retrieved for direct binary comparison. The relevant license notices are already included in the maintainer source bundle. No additional checksum or console test is needed to resolve this header question.

The original RC1 PKG SHA-256 was rechecked successfully. This closes the configuration discrepancy as a technical issue; it does not certify complete GPL corresponding source or eliminate applicable third-party rights obligations. The maintainer should use the current evidence rather than treating older draft observations as new failures. See GPLv3 section 1 and section 6 for the actual source and distribution obligations. No release or visibility change was made.
