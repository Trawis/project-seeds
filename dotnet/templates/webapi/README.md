# ASP.NET Core Web API starter

Requires .NET 10 SDK. Run `dotnet run --project WebApi -- --urls http://127.0.0.1:5080`, then request `/health` and `/api/status`. Publish with `dotnet publish WebApi -c Release`. The example endpoints disclose no configuration or private data. The health endpoint is a liveness check, not a database readiness check. Choose authentication, authorization, TLS termination, data storage and deployment explicitly for the real application.
