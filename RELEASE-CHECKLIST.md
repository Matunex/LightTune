# v1.0 RC1 release checklist

## Verified

- [x] Original PKG checksum recorded.
- [x] Main executable, background service and controller plugin each rebuilt with matching SHA-256 in the original development environment.
- [x] Installation guide, release notes, compatibility notes and issue templates prepared.
- [x] GPL v3 license text added.
- [x] Private source archive assembled; embedded component hashes checked.

## Before public distribution

- [ ] Verify exact corresponding source and notices for linked and packaged SDK/runtime components, including applicable build scripts and original editable assets.
- [ ] Review complete source distribution and update third-party notices.
- [ ] Upload reviewed source and notices alongside the original RC1 PKG and SHA256SUMS.txt.
- [ ] Create tag v1.0-RC1 and release titled LightTune v1.0 RC1; mark as pre-release.
- [ ] Check the release links and assets, then make the repository public.

Do not publish the package or represent the current private source archive as a verified complete corresponding-source distribution until the outstanding checks are resolved.
