# Web Seed

Small web starting points for the technologies already used in the portfolio: plain web, TypeScript, React, Angular and Next.js. No mandatory framework, theme or runtime connection to the seed.

| Starter | Starting point |
|---|---|
| [Static](templates/static/) | Copyable HTML, CSS and JavaScript, no dependencies |
| [TypeScript](templates/typescript/) | Native Vite vanilla TypeScript bootstrap |
| [React](templates/react/) | Native Vite React + TypeScript bootstrap |
| [Angular](templates/angular/) | Native Angular CLI standalone application with routing and SCSS |
| [Next.js](templates/nextjs/) | Native Next.js App Router + TypeScript bootstrap |

The framework directories intentionally contain native bootstrap recipes, not frozen copies of generated upstream projects. Run the recipe at development time in a new parent directory, review generated files and commit the application lockfile. Use Node 24 LTS (at least 24.15.0 for Angular 22). Build with the generated project's npm scripts. For production, distribute only the build output and runtime dependencies required by the selected framework. No code downloads during production setup.

Apply Repo Seed separately with the chosen profile and available conventions. Brand Kit and web plugins remain optional. Avoid installing an API client, state management, authentication or theme library before the actual project needs it. Next.js does not assume the existing vinext or Cloudflare deployment stack.

CI tests the static source and exercises the native bootstrap recipes in clean temporary directories. Network access is needed only for development/CI dependency resolution. Bootstrap CLI versions are pinned; generated dependency ranges are resolved at generation time, not claimed to be identical across dates.
