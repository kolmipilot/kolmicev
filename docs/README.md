<!-- markdownlint-disable MD033 -->

<p align="center">
    <img src="./logo_kolmicev_ca.png" width="320" alt="Logo">
</p>

<h1 align="center">kolmipilot's Combat Engineering Vehicles</h1>
<p align="center">
    <a href="https://github.com/kolmipilot/kolmicev/releases/latest">
        <img src="https://img.shields.io/badge/Version-TMP_VERSION-blue?style=flat-square" alt="kolmipilot's Combat Engineering Vehicles Version">
    </a>
    <a href="https://github.com/kolmipilot/kolmicev/issues">
        <img src="https://img.shields.io/github/issues-raw/kolmipilot/kolmicev.svg?style=flat-square&label=Issues" alt="kolmipilot's Combat Engineering Vehicles Issues">
    </a>
    <a href="https://steamcommunity.com/sharedfiles/filedetails/?id=3865304707">
        <img src="https://img.shields.io/steam/downloads/3865304707.svg?style=flat-square&label=Downloads" alt="kolmipilot's Combat Engineering Vehicles Downloads">
    </a>
    <a href="https://github.com/kolmipilot/kolmicev/blob/main/LICENSE.md">
        <img src="https://files.bistudio.com/public/05cc43a8-c3a7-4355-b138-1a6b5a557da8-1" alt="kolmipilot's Combat Engineering Vehicles License">
    </a>
    <br>
    <img src="https://img.shields.io/github/actions/workflow/status/kolmipilot/kolmicev/hemtt.yml?style=flat-square&label=HEMTT" alt="HEMTT check">
    <img src="https://img.shields.io/github/actions/workflow/status/kolmipilot/kolmicev/style-check.yml?style=flat-square&label=Validate" alt="Validate tools">
</p>

<p align="center">
    <b>Requires <a href="https://github.com/CBATeam/CBA_A3/releases/latest">CBA A3</a></b>. Works with and without <a href="https://github.com/acemod/ACE3/releases/latest">ACE3</a>
</p>

**kolmipilot's Combat Engineering Vehicles** puts four vehicles for combat engineers into one Arma 3 mod: one opens the lane, one bridges the gap, one brings back what broke down, and OPFOR has a recovery vehicle of its own.

| Vehicle | Job | Also available alone |
|---|---|---|
| **M1150 ABV** | Clears lanes through minefields with a plow and line charges, and marks them | [Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3865303015), [GitHub](https://github.com/kolmipilot/kolmiabv) |
| **M1110 JAB** | Lays a 20.7 m bridge that carries tanks, and picks it up again | [Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3865308529), [GitHub](https://github.com/kolmipilot/kolmijab) |
| **M88A2 Hercules** | Lifts, winches, tows and repairs damaged vehicles | [Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3865307469), [GitHub](https://github.com/kolmipilot/kolmihercules) |
| **BREM-1** (OPFOR) | Lifts, winches, tows and repairs damaged vehicles, with a crane that turns | [Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3868170441), [GitHub](https://github.com/kolmipilot/kolmibrem) |

The BLUFOR vehicles come in woodland and sand, the BREM-1 in green and three-colour camouflage.

## Pack or separate mods?

The pack contains the same signed files as the separate mods, with the same class names. Missions made with a separate mod work with the pack and the other way round. You need **either** the pack **or** the separate mods, not both.

## Quick start

1. Find the vehicles in Eden or Zeus under BLUFOR, NATO, Tanks, and the BREM-1 under OPFOR, CSAT, Tanks.
2. Take a seat and open the ACE self interaction menu, or the action menu (mouse wheel) if you play without ACE.

The [guide](./docs/GUIDE.md) shows how they work together and links to the guide of each vehicle.

## Known limits

* A separate vehicle mod beside the pack does no harm in the same version, but is not needed. If it is older, it can take the place of the newer one, and a message tells you to turn it off.
* The vehicles have been tested with one player who joined a running mission, but not yet with several players at once.
* AI drives the vehicles but does not use their engineering equipment.

## Building

This repository holds the pack's own small addon and the list of mods in it, [`sources.toml`](./sources.toml). The vehicles stay in their own repositories.

1. Release the four source mods, or download their release zips into one folder.
2. Run this command in the project folder:

```powershell
python tools/build_pack.py
```

With downloaded zips, add `--from <folder>`. The result is `releases/@kolmicev` and a zip beside it. This needs [HEMTT](https://hemtt.dev/installation/index.html) and Python 3.11 or later.

## Requirements

* **Arma 3:** 2.20 or later, or newer if you use an ACE3 version that asks for it
* **CBA A3:** 3.19.0 or later
* **ACE3:** optional. With it, the functions are in its interaction menu, and its repair and cargo systems work with the vehicles

Everyone on a server needs the mod, and so does the server. The release contains the server key in `keys`.

## Documentation

* [Guide](./docs/GUIDE.md) - Which vehicle for what, and links to the guides of the vehicles
* [Changelog](./CHANGELOG.md)
* [Specification](./SPECIFICATION.md) and [open work](./TODO.md)
* For developers: [HEMTT](./docs/skills/hemtt/skill.md), [Arma 3](./docs/skills/arma3/skill.md), [CBA](./docs/skills/cba/skill.md), [ACE3](./docs/skills/ace/skill.md)

## Contributing

See the [Contributing Setup & Guidelines](./.github/CONTRIBUTING.md).

## Credits

The hulls of the M1150 ABV and the M1110 JAB are derived from ["M1150 ABV Breacher – US Army (WARNO mod)"](https://sketchfab.com/3d-models/m1150-abv-breacher-us-army-warno-mod-5e24a82f057c428882719ef7379de3e8) by [rran81](https://sketchfab.com/rran81). All other parts are kolmipilot's own work.

Based on A3_Mod_Template by WOJTEK885. Includes header files from [CBA_A3](https://github.com/CBATeam/CBA_A3) and development tools derived from [ACE3](https://github.com/acemod/ACE3).

## License

kolmipilot's Combat Engineering Vehicles is licensed under [APL-ND](./LICENSE.md). The hulls by rran81 are not covered by this license. Some files come from other projects and keep their own licenses, see [Third-party notices](./THIRD-PARTY-NOTICES.md).
