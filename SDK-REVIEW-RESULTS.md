# SDK source review — 2026-12-06

The maintainer's uploaded SDK-Review.tar.gz was inspected. SHA-256: ee2d37914152cb9c8e541e45df2db04eef5072c3c3ed5d0b1e64098aa81fb2be.

## Confirmed source evidence

- GoldHEN_Plugins_SDK checkout: bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7, no changes reported in captured git status. Local LICENSE, Makefile, crt/crtprx.c and source/HDE64.c match the previously fetched upstream Git blob SHA-1 identifiers.
- PayloadSDK/sdk-source checkout: 908baf5b1ac3b48bac0bebf213753d65e25e3c77, no changes reported in captured git status. Local README.md, Makefile, crt/crt.c, crt/Makefile, libc/Makefile and libufs/Makefile match upstream Git blob SHA-1 identifiers.
- The archive contains 14 symbolic links, including stdarg.h. The actual Payload tree contains FreeBSD 9.3 headers; the README refers to 9.0. Preserve file-specific BSD and other notices.
- The original OpenOrbis SDK archive SHA-256 was rechecked: 3c7cd5bb593ca74fa1c13fd59f3938dc0fc07985167f7275063019e63abe4526. Original PKG SHA-256 also matches: 7054770701c8a6add4c19151b68887a0f48fddd77712b28d8e899b79c0ad9334.
- A consolidated private source review ZIP was prepared with both supplied SDK source snapshots in a nested TAR, preserving symlinks and omitting 21 generated .so stubs, each with a matching C source file.

## Unresolved

ControllerTests/GoldHEN_Plugins_SDK was absent from the archive and the revision capture reported no such directory. The historical controller build links that checkout's crtprx.o. The root GoldHEN SDK is a candidate but not verified as the exact source of that object. The Payload service uses sdk-new, not the supplied source checkout; installed runtime correspondence is not established. OpenOrbis unpinned linked runtime source revisions and original vector/font generation inputs remain unresolved. The OFL FAQ allows graphical output from fonts without making ordinary artwork OFL-licensed; that does not alone resolve the embedded glyph atlas or GPL preferred-source obligations. See https://openfontlicense.org/ofl-faq/ and https://www.gnu.org/licenses/gpl-faq.html.

No full SDK uploads or repeat console tests are requested. The review does not certify complete corresponding source. Keep the tested binary and existing release draft private.

## Maintainer clarification: shared GoldHEN SDK

On 2026-12-06 the maintainer confirmed that the two GoldHEN SDK directories were consolidated into the root `GoldHEN_Plugins_SDK` checkout. The missing `ControllerTests/GoldHEN_Plugins_SDK` directory is therefore expected, not a request for a second source snapshot. The archived controller build script retains the historical path. For future builds point `GOLDHEN_SDK` at the shared checkout. The supplied shared source revision is `bcea3c7ef01dac6d7f9f49ebf9e90fe66d86f5f7`. This clarification supersedes earlier duplicate-checkout requests; it is maintainer testimony, not an independent binary-to-source verification of the historical CRT object. Other outstanding source correspondence questions are unchanged.


## Embedded component and UI asset checks

The supplied consolidated RC1 source ZIP was inspected directly. Decoding the byte arrays in `service_v099c_embedded.h` (90,744 bytes) and `lc_prx_embedded.h` (54,608 bytes) yields SHA-256 `d739147dc921237da4482a8cc3fd292d43c2a93519d7f4233d4bf503fab9f195` and `92b77451806711bcf3439f70cc78d8f572e51e1f72335e43bf2419ad90fbdd1e`, respectively, matching the recorded local component builds. This confirms embedded component identity, not SDK runtime source provenance.

All nine UI raster assets in `lt_ui_assets.h` were recovered as RGBA PNGs. A new Python/Pillow extraction and encoding utility was tested by decoding, comparing every pixel, re-encoding and checking the regenerated header against the PNGs. All nine passed. The recovered raster assets and utility are a separate private supplement, `LightTune-RC1-UI-assets.zip`, SHA-256 `c4866386cd207f9a3e38d2f2f80ae88ae2ddd397addad0815213e1487d95f3fb`. They are not the original editable vector sources. The original font inputs are still unavailable; no font files are included in the supplement. No changes were made to the tested PKG or release draft. The original PKG SHA-256 was rechecked successfully.

## Raster font editing tool

Added `tools/font_atlas_tool.py` (Python 3 with Pillow). Run `python tools/font_atlas_tool.py extract PATH_TO/font_atlas.h atlas` to recover three grayscale PNGs and JSON metadata, or `python tools/font_atlas_tool.py encode PATH_TO/new_font_atlas.h atlas` to regenerate the C++ arrays. The local round-trip test compared all 915,840 alpha bytes and 285 advance values and cell dimensions against the original header; all matched. The utility is new, not the original Inter font rasterizer, and does not resolve original font provenance or legal correspondence by itself. Both existing release ZIPs passed integrity tests and the PKG SHA256 matched. No replacement release asset or console rebuild is requested. Remaining review concerns are original editable input provenance and linked runtime correspondence.


## Payload SDK local runtime comparison — 2026-12-07

The maintainer ran a read-only `cmp -s` comparison of `PayloadSDK/sdk-source/crt/crt1.o` against `PayloadSDK/sdk-new/target/lib/crt1.o`, and of `PayloadSDK/sdk-source/libc/libc.a` against `PayloadSDK/sdk-new/target/lib/libc.a`. Both returned MATCH. This is direct evidence of byte-for-byte equality of these two local build artifacts and installed copies. Together with the previously captured clean source checkout and source snapshot, it strengthens the corresponding-source evidence. It is not a fresh independent rebuild or a comparison of every SDK library. Earlier statements that these two installed files had not been compared are superseded. No further comparison of these same two files is requested. The original PKG is unchanged.
