# MR Portal documentation

[English overview](../README.md) · [Описание на русском](README.ru.md) · [Configuration](configuration.md) / [Настройки](configuration.ru.md)

## Crafting and controls

- **[Portal Staff](../src/main/resources/data/mr_portal/recipes/portal_staff.json)** (`mr_portal:portal_staff`): obsidian in all four corners, a Nether Star in the center and Eyes of Ender in the four remaining slots.
- **[Teleport Scroll](../src/main/resources/data/mr_portal/recipes/teleport_scroll.json)** (`mr_portal:teleport_scroll`): put paper in the center and an ender pearl on each side. Makes **two** scrolls.
- **Infinite Portal Staff** (`mr_portal:infinite_portal_staff`): the creative item; no survival crafting recipe.

Use the waypoint menu to add, rename or delete points and mark one as your favorite. Quick travel to that favorite prefers the infinite staff, then the regular staff, then a scroll. Resources are consumed at activation after the preview delay, not when you press the key.

## For addon authors

Register an [`MRPortalTeleportHandler`](../src/main/java/com/mentality/mrportal/api/MRPortalTeleportHandler.java) with [`MRPortalApi.registerTeleportHandler`](../src/main/java/com/mentality/mrportal/api/MRPortalApi.java). The highest priority wins; ties are broken by handler ID. The default handler has priority `0`. `canStartTeleport` must not consume resources. The base mod handles payment after that check; `startTeleport` then performs the transition. Override `usesDefaultPreviewSpark()` if the addon supplies its own preview.

## Build

Use the repository’s Gradle wrapper; the [GitHub build workflow](../.github/workflows/build.yml) uses JDK 25. The mod itself targets **Java 17**. With the build JDK selected:

```sh
./gradlew build
```

CI runs the wrapper and build on pushes and pull requests, then checks the normal JAR metadata, license and entrypoints before saving artifacts. It does not publish releases.

The playable artifact for this checkout is `build/libs/mr-portal-2.3.0.jar`. The `-sources.jar` contains source code, not the mod for your game.

## Release and development history

| Looking for | Where to go |
| --- | --- |
| Release 2.3 | [Changes in English](releases/2.3.md) · [Изменения на русском](releases/2.3.ru.md) |
| Earlier releases | [Changelogs](releases/) · [Archived player guides](archive/readmes/) |
| Development notes | [Obsidian board](development/board/README.md) · [Phase reports and audits](development/reports/) |

Earlier guides and reports record the versions they describe; command output and old checkout paths in the reports are historical. Use the current links and paths above when working with this repository.
