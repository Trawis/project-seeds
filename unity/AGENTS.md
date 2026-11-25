# AGENTS.md

Scoped instructions for `unity/`. They add to the root `AGENTS.md` and `.agents/project.md`.

- Create projects and asset metadata with Unity Hub or the editor. Never invent, rewrite or copy existing `.meta` GUIDs.
- Do not impose a render pipeline, game framework, AI packages, input architecture or gameplay systems.
- New game projects keep `Packages/manifest.json`, `Packages/packages-lock.json`, `Assets/` and `ProjectSettings/` tracked and ignore generated caches (`templates/common/.gitignore`).
- Do not copy assets, credentials or business logic from other game projects.
- CI runs only the source-control overlay tests. Real Unity validation needs a licensed editor and is never implied by CI; report it as not performed.
