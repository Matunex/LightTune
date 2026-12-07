# RC1 source and licensing — current release information

LightTune's original project code is offered under GPL-3.0. Third-party components retain their own applicable terms. The RC1 source asset contains the app, service and plugin source, build instructions, local SDK source snapshots, editable raster assets, conversion utilities and license notices. Use the source asset accompanying the PKG, not merely GitHub's automatic source archive.

## Source and notices

- [Dependency source references](DEPENDENCY-SOURCES.md): OpenOrbis v0.5.4, musl, SDL-PS4, LLVM v1.2, GoldHEN and Payload SDK source references and evidence.
- [Third-party notices](THIRD_PARTY_NOTICES.md) and [GPL-3.0 license](LICENSE).
- [Build notes](BUILDING.md) and the detailed build instructions inside the source asset.
- [SDK review results](SDK-REVIEW-RESULTS.md).

The archive contains historical internal review documents dated December 6. Read them with the subsequent evidence in DEPENDENCY-SOURCES.md and MAINTAINER-HANDOFF.md: the installed Payload SDK crt1.o and libc.a matched the source-tree build outputs; the maintainer confirmed the shared GoldHEN checkout and project-created artwork; the libc++ header difference is explained by a generated configuration block. These updates supersede the corresponding earlier unresolved observations. Historical notes are retained as an audit trail, not current instructions to stop the release.

## Remaining limits

The LLVM runtimes use permissive terms, including applicable LLVM exceptions; see https://llvm.org/docs/DeveloperPolicy.html. GPLv3 section 1 excludes qualifying System Libraries and unmodified general-purpose tools from Corresponding Source; see https://www.gnu.org/licenses/gpl-3.0.html and https://www.gnu.org/licenses/gpl-faq.html. Neither GPLv3 nor the LLVM license requires identical hashes for independently built binaries. The exact extent of the system-library exception depends on the component and its use; this document does not assert a blanket exemption. The original component builds were verified in the maintainer's environment, not independently rebuilt from the standalone archive in a clean environment. Full object-level runtime provenance and third-party rights have not been independently certified.

The technical review recommends proceeding to the maintainer's final release decision rather than repeating checksum or console tests. Before publication the maintainer must be satisfied that the attached source and referenced materials are the applicable corresponding source, that all required notices are available and that the maintainer has redistribution rights. This is not a legal opinion or a certification of compliance. If a concrete missing required source or notice is identified, supply it before distributing the affected binary. No public release or visibility change has been performed by this review.
