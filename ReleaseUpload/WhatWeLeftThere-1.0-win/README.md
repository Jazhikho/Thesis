# Thesis

Ren'Py visual novel / narrative game project.

## Project structure

- **game/** — All game content (Ren'Py requirement).
  - **Scripts/** — Story (labels, chapters, routes) and subsystems.
  - **images/** — Sprites and backgrounds.
  - **audio/** — Music and sound effects.
  - **gui/** — UI assets and screen assets.
- **Docs/** — Design docs (GDD.md, Assets.md).
- **Tests/** — Test scenes or test notes for critical logic.
- **game/*.rpy** — Orchestration scripts, used to control foundation and flow

## Requirements

- [Ren'Py](https://www.renpy.org/) (recommended: 8.x or current LTS).

## Running the game

1. Open the project in the Ren'Py launcher (point it at this folder).
2. Launch the game from the launcher.

## Building

Use the Ren'Py launcher: **Build Distributions** and pick the target platform.

## Large files

Images and audio are marked as binary in `.gitattributes`. For very large repositories, consider [Git LFS](https://git-lfs.github.com/) or external asset hosting.

## Language Support

This game is currently projected to support English only. Other languages will be added if requested.

## Distribution

Raw code will be stored on github. Itch.io will be used as the distribution channel. Targetted platforms will be Web, Windows, and Android.