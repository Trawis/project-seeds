# Python Seed

Small starting points for standalone Python projects. The first template is a standard-library command-line application. Use it as source, not a runtime dependency.

## Start

Copy the contents of `templates/cli/` into a new project directory. Run:

```sh
python main.py --name World
python -m unittest discover -s tests -v
```

The CLI template has an explicit entry point, argument validation and tests. It requires no third-party runtime packages. The seed is validated on Python 3.14 on Linux and Windows. Choose the supported Python version for each new application explicitly.

Use [Repo Seed](https://github.com/Trawis/repo-seed) separately to install project guidance with the appropriate profile and conventions. Do not copy its repository implementation or maintainer workflows into consumers.

## Scope

A small CLI also works as a starting point for scripts. Additional package/library or application templates are deferred until there is a concrete need. No project generator, mandatory plugin loader or runtime download is introduced.

The inherited Repo Seed Pack 6.0.3 release is unrelated to Python Seed and is not a Python application template. Its removal and the first Python Seed release are separate decisions.
