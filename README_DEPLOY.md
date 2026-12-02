# Deploying the Humanoid Warfare legal pages (free)

Nothing here has been deployed. These are static files: `index.html`, `eula.html`, `terms.html`, `privacy.html`, `refund.html`, `content.html`, `credits.html`, `style.css`, `.nojekyll`. Sources are in `src/*.md`; rebuild with `python3 build.py` (needs the `markdown` package).

**Before you deploy:** have a lawyer review, then rebuild. Identity fields are already filled (Troy Chestnut; sole proprietor; Support.humanoidwarfare@gmail.com; notice address only on the legal pages). The only `[TROY: …]` blank left in `src/` is the **effective date**, which is set at launch. After the site is live, find-and-replace `https://blihtzed-png.github.io/humanoid-warfare-legal` with the real URL in `src/*.md` and in the game / Steamworks fields, then rebuild. Do not publish with `https://blihtzed-png.github.io/humanoid-warfare-legal` or an empty effective date. Keep the "Template" banner until the lawyer signs off, then remove it.

## Option A: GitHub Pages (free; needs a GitHub account)
Docs: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
1. Create a **public** repo, for example `humanoidwarfare-legal`. (Pages on a free account needs a public repo.)
2. Upload the contents of this folder (not the folder itself) to the `main` branch root. Include `.nojekyll`.
3. Repo → Settings → Pages → Build and deployment → Source: **Deploy from a branch** → Branch `main`, folder `/ (root)` → Save.
4. After a minute the site is at `https://<your-user>.github.io/humanoidwarfare-legal/`. The Privacy URL is `.../privacy.html`.
5. Optional custom domain: Settings → Pages → Custom domain.

CLI version (from this folder, with `gh` logged in):
```
git init && git add . && git commit -m "Legal pages"
gh repo create humanoidwarfare-legal --public --source . --push
gh api -X POST repos/<your-user>/humanoidwarfare-legal/pages -f "source[branch]=main" -f "source[path]=/"
```

## Option B: Vercel (free Hobby plan; needs a Vercel account)
Docs: https://vercel.com/docs/deployments · CLI: https://vercel.com/docs/cli
```
cd legal_site
npx vercel        # first run links a new project; accept defaults (no build command, output = this folder)
npx vercel --prod
```
The site is at `https://<project>.vercel.app/privacy.html`.

## After deploying
1. Open every page and every link.
2. Put the URLs in: Steamworks store page (website / support / privacy link fields), `DefaultGame.ini` (`Homepage`, `PrivacyPolicy`, `SupportContact`), and the About screen.
3. Paste the EULA text (from `src/eula.md`) into Steamworks: App Admin → Installation → EULA.
4. When any policy changes: edit `src/*.md`, rebuild, redeploy, bump `LegalVersion` in the game so players re-accept.
