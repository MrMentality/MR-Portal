<div align="center">

<img src="src/main/resources/assets/mr-portal/icon.png" alt="MR Portal" width="96" />

# Mentalitys | MR Portal

**Mark your home, open a portal on the trail, and let your friends follow you through.**

![Minecraft](https://img.shields.io/badge/Minecraft-1.20.1-558B2F?style=flat-square)
![Loader](https://img.shields.io/badge/Loader-Fabric-DBB68B?style=flat-square)
[![GitHub releases](https://img.shields.io/badge/GitHub-Releases-24292F?style=flat-square&logo=github)](https://github.com/MrMentality/MR-Portal/releases)
[![Modrinth](https://img.shields.io/badge/Modrinth-Download-1BD96A?style=flat-square&logo=modrinth)](https://modrinth.com/mod/mr-portal)

[Русский](docs/README.ru.md) · [Configuration](docs/configuration.md) · [Release notes](docs/releases/2.3.md)

</div>

MR Portal brings *Magic Rampage*–inspired travel to Minecraft. Your waypoint list is personal; the temporary portal is not. Other players and mobs can follow you through the source portal before it closes.

## Your first trip

1. At the place you want to return to, right-click with a **Portal Staff** or **Teleport Scroll**. Choose **Add** and name the waypoint.
2. Go somewhere else in the same dimension. Right-click again, select the saved waypoint and choose **Teleport**. The spark marks where the portal will appear; opening the menu alone costs nothing.
3. Walk into the portal once it opens. The staff spends ender pearls when you start the portal, not when you step through it.

| Travel item | Survival cost per trip | Destination |
| --- | --- | --- |
| Portal Staff | 3 ender pearls; 60-second cooldown by default | Same dimension |
| Teleport Scroll | 1 scroll; no pearl cost or staff cooldown | Same dimension |
| Infinite Portal Staff (creative/admin) | No cost or cooldown | Any saved dimension |

Creative-mode players can travel between dimensions without the normal survival cost or cooldown.

**A route you use often?** Mark one waypoint as your favorite. Press the grave-accent key (`` ` ``) to open its portal after a short preview, without opening the menu. **V** opens the waypoint list when you carry a staff or scroll. Both keys can be reassigned in Controls.

## Installation

Use **Minecraft 1.20.1**, **Java 17+**, **Fabric Loader 0.18.4+** and [Fabric API](https://modrinth.com/mod/fabric-api). Put the matching MR Portal JAR in `mods/` on the client and on a multiplayer server. For [GitHub release 2.3](https://github.com/MrMentality/MR-Portal/releases/tag/2.3), use `mr-portal-2.3.0.jar`, not the `-sources.jar`.

The mod creates `config/mr_portal.json`. To change settings from the client’s Mods menu, install **Mod Menu** and **Cloth Config**. For servers or manual editing, see the [configuration reference](docs/configuration.md). Waypoints are stored separately in each world.

## Addons and source

Version 2.3 lets an addon replace how a validated teleport is carried out. The base mod still checks the waypoint, dimension, items and cooldown. [Chrono Portal](https://github.com/MrMentality/Chrono-Portal) is a separate addon, not a requirement for using the staff or scroll.

[Report an issue](https://github.com/MrMentality/MR-Portal/issues) with your Minecraft, Fabric Loader and mod versions.

[Recipes, API and build instructions](docs/README.md) · [2.3 changes](docs/releases/2.3.md) · [GPL-3.0-only license](LICENSE)
