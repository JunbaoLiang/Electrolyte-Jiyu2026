# Source Snapshot

Export date: 2026-08-07 (America/New_York)

Internal research-tree HEAD at export:
`12735fc4648176aab10ec4a6c6803ec320e26f50`

This public repository is a curated export, not a mirror of that internal Git
history. Several authoritative research artifacts were untracked in the internal
tree, and the working tree also contained unrelated legacy deletions and active
simulation output. The public initial commit therefore starts a clean history and
records file-level checksums in `MANIFEST.sha256`.

Selection rules:

- include compact inputs, reviewed analysis code/results, the diagnostic
  specification, and the reviewed source patch;
- exclude active and archived trajectories, scheduler output, optimizer scratch
  state, private planning/coordination files, credentials, caches, binaries, and
  machine-specific environment files;
- exclude provisional numerical force fields and third-party parameter databases
  pending scientific and redistribution review; and
- preserve scientific uncertainty and limitations in public documentation.

The internal commit identifier is provenance metadata only. It does not imply that
this public tree can be regenerated from an internal clean checkout of that commit.
