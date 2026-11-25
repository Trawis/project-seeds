# Angular standalone application

Use Node 24 LTS (24.15.0 or newer) and npm. Run in a new parent directory during development:

```sh
npm exec --yes --package=@angular/cli@22.3.0 -- ng new starter-app --standalone --routing --style=scss --strict --skip-git --skip-install --package-manager=npm --defaults --interactive=false
cd starter-app
npm install
npm ci
npm run build
```

The native generator owns the project structure. Change `starter-app` to the desired project name. Review the generated source and commit its package-lock.json. Subsequent installs use npm ci. The CLI version is pinned, but generated dependency ranges can resolve differently over time. Review dependency advisories before deployment.

Run npm start to develop locally. The generated Angular workspace uses standalone APIs, routing, strict TypeScript and SCSS. Serve the browser build output on an appropriate static host; configure SPA routing as needed.

Add project-specific functionality and optional modules only when needed. Apply Repo Seed independently.
