# Guide: Combat Engineering Vehicles

## Which vehicle for what

| Obstacle | Vehicle | Guide |
|---|---|---|
| Minefield, wire, fences, walls | M1150 ABV | [ABV guide](https://github.com/kolmipilot/kolmiabv/blob/main/docs/GUIDE.md) |
| Ditch, river, destroyed bridge, up to about 18 m | M1110 JAB | [JAB guide](https://github.com/kolmipilot/kolmijab/blob/main/docs/GUIDE.md) |
| Damaged or stuck vehicles, BLUFOR | M88A2 Hercules | [Hercules guide](https://github.com/kolmipilot/kolmihercules/blob/main/docs/GUIDE.md) |
| Damaged or stuck vehicles, OPFOR | BREM-1 | [BREM-1 guide](https://github.com/kolmipilot/kolmibrem/blob/main/docs/GUIDE.md) |

## A breach with the three BLUFOR vehicles

1. The **ABV** stops short of the minefield. The commander prepares, fires and detonates a line charge. The driver or the commander lowers the plow and switches lane marking on, then the driver drives the lane.
2. The **JAB** follows the flags to the gap and lays its bridge. The assault crosses. The JAB crosses last and picks the bridge up from the far side.
3. The **Hercules** waits behind. It pulls damaged vehicles out of the lane with its winch and tows them back.

## Controls at a glance

| Vehicle | Where | Main entries |
|---|---|---|
| ABV, commander | ACE self interaction or action menu | Prepare launcher, Fire line charge, Detonate line charge |
| ABV, both | ACE self interaction or action menu | Raise/lower plow, Switch lane marking on/off, spacing |
| JAB, both | ACE self interaction or action menu | Lay bridge, Pick up bridge, Stop and stow launcher |
| Hercules, all | ACE self interaction or action menu | Crane, spade, winch, tow |
| Hercules, all | Page Up and Page Down | Raise and lower, pull in and let out |
| BREM-1, all | ACE self interaction or action menu | Crane, turning, boom, blade, winch, tow |
| BREM-1, all | Page Up and Page Down, Home and End, Insert and Delete | Hook or winch, turn the crane, boom |

Keys and settings are listed under the name of each separate mod, not under the name of the pack.

## For mission makers

| Class | Object |
|---|---|
| `kolmiabv_abv`, `kolmiabv_abv_sand` | M1150 ABV |
| `kolmijab_jab`, `kolmijab_jab_sand` | M1110 JAB |
| `kolmijab_bridge`, `kolmijab_bridge_sand` | Laid bridge |
| `kolmihercules_m88a2`, `kolmihercules_m88a2_sand` | M88A2 Hercules |
| `kolmibrem_brem1`, `kolmibrem_brem1_camo` | BREM-1 |

A mission needs only the addons of the vehicles in it, so players with the separate mods can join missions made with the pack.

## For server owners

The pack contains five keys in `keys`: its own and one for each vehicle mod. They are the same keys as in the separate mods of the same version, so a server with the keys of the pack also accepts players who use the separate mods.

## Known limits

- A separate vehicle mod beside the pack does no harm in the same version, but is not needed. If it is older, it can take the place of the newer one, and a message tells you to turn it off.
- The vehicles have been tested with one player who joined a running mission, but not yet with several players at once.
- AI drives the vehicles but does not use their engineering equipment.
