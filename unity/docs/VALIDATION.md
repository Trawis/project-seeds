# Validation

## Seed checks

Run `python -m unittest discover -s tests -v` with Python and Git installed. The tests exercise the actual shared ignore file in a disposable Git repository. They prove that generated caches and local files are excluded and important project source and locks are retained.

## New Unity project

Use the editor version recorded in ProjectSettings/ProjectVersion.txt. Confirm the native scene imports and plays without errors. Run relevant Edit Mode tests for plain logic and Play Mode tests for lifecycle and runtime behavior in the Unity Test Runner. A fresh project with no tests is not a tested game. Build and launch a player for the actual target platform before distribution.

Build CI may use a manually triggered licensed Unity environment when a consuming game needs it. Do not copy another project's credentials, activation workflow or application-specific CI. Avoid automatically triggering expensive editor builds on documentation changes. Keep license files and tokens private. The seed CI does not perform these editor checks.

## References

- [Unity Hub](https://docs.unity3d.com/Manual/GettingStartedUnityHub.html)
- [Unity Test Framework](https://docs.unity3d.com/Packages/com.unity.test-framework@latest)
- [Unity package lock files](https://docs.unity3d.com/Manual/upm-conflicts-auto.html)
