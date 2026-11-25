# Next.js App Router

Use Node 24 LTS (24.15.0 or newer) and npm. Run in a new parent directory during development:

```sh
npm exec --yes --package=create-next-app@16.4.6 -- create-next-app starter-app --ts --app --no-tailwind --no-eslint --no-src-dir --use-npm --skip-install --disable-git --empty --yes
cd starter-app
npm install
npm ci
npm run build
```

The native generator owns the project structure. Change `starter-app` to the desired project name. Review the generated source and commit its package-lock.json. Subsequent installs use npm ci. The CLI version is pinned, but generated dependency ranges can resolve differently over time. Review dependency advisories before deployment.

Run npm run dev to develop locally, and npm run start for a production Node server after building. Configure the actual hosting strategy explicitly; do not assume Cloudflare or vinext.

Add project-specific functionality and optional modules only when needed. Apply Repo Seed independently.
