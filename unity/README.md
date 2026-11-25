# Unity Seed

A small native Unity project bootstrap for the portfolio's Unity games and apps. The initial reference is Unity 6.3, matching the GreyZone project (6000.3.16f1). Use an appropriate supported patch of the selected editor line for new projects; record the exact generated editor version.

| Starter | Starting point |
|---|---|
| [2D](templates/2d/README.md) | Native Unity Hub 2D template |
| [3D](templates/3d/README.md) | Native Unity Hub 3D template |
| [Shared overlay](templates/common/) | Git ignore rules for new Unity projects |

The editor creates the actual scenes, assets, package lock and settings. This repository does not duplicate Unity Hub templates or ship GreyZone assets, gameplay, packages or private configuration. Select a render pipeline and target platforms for each game, not globally. Apply the shared overlay to a new project only; reconcile existing files instead of overwriting them. Apply [Repo Seed](https://github.com/Trawis/repo-seed) separately with profile game and csharp,unity conventions in the created game.

See [local validation](docs/VALIDATION.md). The seed CI checks Git ignore behavior and repository changes without a Unity editor. Editor import, Play Mode, Edit Mode and player builds are not validated here; a licensed Unity environment is required.

The inherited Repo Seed Pack 6.0.3 release is unrelated to Unity Seed. It remains in release history pending separate cleanup; the old pack implementation is removed from the source tree.
