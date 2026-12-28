# Guide: Combat Engineering Vehicles

## Which vehicle for what

| Obstacle | Vehicle | Guide |
|---|---|---|
| Minefield, wire, fences, walls | M1150 ABV | [ABV guide](https://github.com/kolmipilot/kolmiabv/blob/main/docs/GUIDE.md) |
| Ditch, river, destroyed bridge, up to about 18 m | M1110 JAB | [JAB guide](https://github.com/kolmipilot/kolmijab/blob/main/docs/GUIDE.md) |
| Damaged or stuck vehicles | M88A2 Hercules | [Hercules guide](https://github.com/kolmipilot/kolmihercules/blob/main/docs/GUIDE.md) |

## A breach with all three

1. The **ABV** stops short of the minefield. The commander prepares, fires and detonates a line charge. The driver lowers the plow, switches lane marking on and drives the lane.
2. The **JAB** follows the flags to the gap and lays its bridge. The assault crosses. The JAB crosses last and picks the bridge up from the far side.
3. The **Hercules** waits behind. It pulls damaged vehicles out of the lane with its winch and tows them back.

## Controls at a glance

| Vehicle | Where | Main entries |
|---|---|---|
| ABV, commander | ACE self interaction | Prepare launcher, Fire line charge, Detonate line charge |
| ABV, driver | ACE self interaction | Raise/lower plow |
| ABV, both | ACE self interaction | Switch lane marking on/off, spacing |
| JAB, both | ACE self interaction | Lay bridge, Pick up bridge, Stop and stow launcher |
| Hercules, all | Scroll menu or ACE self interaction | Crane, spade, winch, tow |
| Hercules, all | Page Up and Page Down | Raise and lower, pull in and let out |

Keys and settings are listed under the name of each separate mod, not under the name of the pack.

## For mission makers

| Class | Object |
|---|---|
| `kolmiabv_abv`, `kolmiabv_abv_sand` | M1150 ABV |
| `kolmijab_jab`, `kolmijab_jab_sand` | M1110 JAB |
| `kolmijab_bridge`, `kolmijab_bridge_sand` | Laid bridge |
| `kolmihercules_m88a2`, `kolmihercules_m88a2_sand` | M88A2 Hercules |

A mission needs only the addons of the vehicles in it, so players with the separate mods can join missions made with the pack.

## For server owners

The pack contains four keys in `keys`: its own and one for each vehicle mod. They are the same keys as in the separate mods of the same version, so a server with the keys of the pack also accepts players who use the separate mods.

## Known limits

- A separate vehicle mod beside the pack does no harm in the same version, but is not needed. If it is older, it can take the place of the newer one, and a message tells you to turn it off.
- None of the vehicles has been tested with several players at once or with players who join a running mission.
- AI drives the vehicles but does not use their engineering equipment.
