# MR Portal configuration

[Back to MR Portal](../README.md) · [Русский](configuration.ru.md)

MR Portal creates `config/mr_portal.json` on startup. For a multiplayer game, the server owns gameplay costs and cooldowns: changing a client file does not override them. To edit the file by hand, stop the game or server, edit it and start it again. Mod Menu and Cloth Config provide an optional client settings screen.

| Key | Default | Meaning |
| --- | --- | --- |
| `language` | `auto` | Language: `auto`, `en` or `ru`. |
| `maxWaypoints` | `10` | Maximum waypoints per player. |
| `portalPearlCost` | `3` | Ender pearls per regular staff activation. |
| `cooldownSeconds` | `60` | Regular staff cooldown in seconds. |
| `quickFavoritePortalDelayTicks` | `30` | Delay in ticks before activating the favorite portal. |
| `portalOpenDelay` | `60` | Opening time in ticks. |
| `portalActiveTicks` | `100` | Time the opened portal can remain active, in ticks. |
| `portalCloseDelayTicks` | `60` | Delay in ticks before closing after travel. |
| `applyBlindnessOnTeleport` | `true` | Apply Blindness to the traveller. |
| `blindnessDuration` | `40` | Blindness duration in ticks. |
| `portalScale` | `1.5` | Portal size multiplier. |
| `portalSpawnDistance` | `2.2` | Distance in blocks from the player to the entrance. |
| `portalVerticalOffset` | `0.0` | Vertical shift of the entrance in blocks. |
| `portalAnimationSpeed` | `1.0` | Portal animation speed multiplier. |
| `portalExitBehindDistance` | `0.2` | Distance in blocks behind the traveller at which the exit portal appears. |

At 20 ticks per second, 60 ticks is three seconds. Player waypoints are stored in the world folder as `mr_portal_waypoints.json`, not in this config.
