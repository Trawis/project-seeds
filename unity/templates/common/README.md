# Unity source-control overlay

Copy `.gitignore` to a newly generated Unity project, or review and merge its rules with the editor's existing ignore file. Do not overwrite another project's settings. This is an overlay, not an editor project. Track Assets including .meta files, Packages/manifest.json, Packages/packages-lock.json and ProjectSettings. Editor-generated caches, local settings and activation files are excluded. Choose Git LFS explicitly if the game has large assets; no mandatory LFS patterns are imposed.
