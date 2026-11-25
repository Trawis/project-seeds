# Vanilla TypeScript with Vite

Use Node 24 LTS (24.15.0 or newer) and npm. Run in a new parent directory during development:

```sh
npm exec --yes --package=create-vite@8.0.0 -- create-vite starter-app --template vanilla-ts --no-interactive
cd starter-app
npm install
npm ci
npm run build
```

The native generator owns the project structure. Change `starter-app` to the desired project name. Review the generated source and commit its package-lock.json. Subsequent installs use npm ci. The CLI version is pinned, but generated dependency ranges can resolve differently over time. Review dependency advisories before deployment.

Run npm run dev to develop locally. Deploy dist/ to a static host; configure base paths and SPA routing if needed.

Add project-specific functionality and optional modules only when needed. Apply Repo Seed independently.
