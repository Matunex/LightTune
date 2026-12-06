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
