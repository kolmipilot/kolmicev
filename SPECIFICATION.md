---
title: Specification
status: draft 1, awaiting review
updated: 2026-12-28
tags: [kolmicev, specification]
---

# kolmipilot's Combat Engineering Vehicles: Specification

This draft becomes the project's source of truth once kolmipilot approves it. Tasks are in [[TODO]].

| Mark | Meaning |
|---|---|
| **[Decided]** | Chosen by kolmipilot, with the date. |
| **[Proposed]** | A recommendation, not decided until kolmipilot agrees. |

## 1. Goal

**[Decided] 2026-12-28.** One mod that is a compilation of the three vehicles: M1150 ABV, M1110 JAB and M88A2 Hercules. The name "Combat Engineering Vehicles" and the prefix `kolmicev` are **[Proposed]**.

**[Decided] 2027-01-01.** The BREM-1 for OPFOR is the fourth vehicle of the pack.

## 2. How the pack is made [Proposed]

The pack takes over the signed release files of the four mods unchanged, instead of copying their sources.

- **C1.** Class names, addon names and settings are the same as in the separate mods. Missions work with either.
- **C2.** The PBOs, signatures and keys are the same files. A server with the keys of the pack also accepts players with the separate mods of the same version.
- **C3.** Every vehicle has one source, its own repository. A fix is made there once.
- **C4.** `sources.toml` lists the exact versions. `tools/build_pack.py` puts the release together and stops if a file, signature, key or notice is missing.

- **C5.** Loading a separate vehicle mod beside the pack must not break anything (kolmipilot, 2026-12-28). The files have the same names, so the game loads each one only once, from the mod that comes last in its order. If that copy is older than the one in the pack, or if files of two copies are mixed, the player gets a message that names the mod to turn off.

Rejected: copying the addons under a new prefix. Every model, texture and class would exist twice, missions would not be interchangeable, and each fix would have to be made twice.

## 3. Architecture

| Part | Responsibility |
|---|---|
| `addons/main` | The pack's own addon. Requires the four vehicles and warns about old or mixed copies of them. |
| `sources.toml` | The mods in the pack and their versions. |
| `tools/build_pack.py` | Builds the release. |

The check in `addons/main` is the only script code in the pack. Behaviour of the vehicles belongs in their own mods.

## 4. Releasing a new version

1. Release the changed vehicle in its own repository.
2. Update its version in `sources.toml`. Enter the same version in `SOURCES` in `addons/main/script_component.hpp`.
3. Raise the version in `addons/main/script_version.hpp` and add an entry to `CHANGELOG.md`.
4. Run `python tools/build_pack.py`.
