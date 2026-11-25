# .NET Seed

Independently usable .NET 10 LTS starters. Each template is a source starting point, not a runtime dependency on this repository. Inspired by the platform choices in ICSoft.Office, DbcExplorer and RiskAware; no application-specific code or configuration is imported.

| Template | Purpose |
|---|---|
| [Console](templates/console/) | Command-line tools |
| [Library](templates/library/) | Class library with dependency-free smoke tests |
| [Web API](templates/webapi/) | ASP.NET Core HTTP API with native health checks |
| [WinForms](templates/winforms/) | Native Windows desktop application |

Copy the selected directory into a new project and rename the sample project and namespaces. Use .NET 10 SDK, and Windows for running WinForms. Build and run using the template README. Apply Repo Seed separately using the appropriate profile and conventions. This repository does not supply a common application framework.

Authentication, persistence, EF Core, dependency injection beyond the framework defaults, update systems and packaging are chosen per application; no production credentials or endpoints are included. WPF and MVC templates are deferred until a new project needs them; the SDK's native templates remain available.

CI builds all four starters, executes console and library smoke checks, probes the HTTP API on loopback and publishes it. WinForms is compiled on Windows; interactive desktop testing is not performed. Published artifacts and releases are separate decisions.
