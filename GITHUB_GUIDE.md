# Tryon Website — GitHub Pages Upload Guide (English + Hinglish)

## What is in this folder
- `*.html` — 36 ready pages (home, services, products, tools, contact …) · `assets/` — css, js, images
- `assets/js/config.js` — **the only file you must edit** (email, WhatsApp, form endpoint, AI backend, site URL)
- `assets/js/i18n/` — translations (Hindi, Gujarati, Spanish, French, Arabic)
- `backend/` — optional AI chat server (NOT for GitHub Pages) · `tools/` — optional page generator
- `.nojekyll`, `404.html`, `sitemap.xml`, `robots.txt` — already included

## Step 1 — Create the repository / Repo banao
1. github.com → **New repository** → name e.g. `tryon-website` → **Public** → Create.
2. Hinglish: GitHub pe login karo → New repository → naam do → Public rakho → Create.

## Step 2 — Upload files / Files upload karo
**Easy (browser):** open the repo → **Add file → Upload files** → unzip this zip and drag **everything inside the folder** (not the folder itself; include hidden `.nojekyll`) → **Commit changes**.
Hinglish: zip extract karo, folder ke *andar* ki saari files drag-drop karo (folder khud nahi), phir Commit.
> Tip: `index.html` must be at the repo root, not inside a sub-folder.

**Git command line:**
```
cd tryon-website-folder
git init && git add . && git commit -m "Tryon website"
git branch -M main
git remote add origin https://github.com/tryontechindia-code/tryon-website.git
git push -u origin main
```

## Step 3 — Turn on Pages / Pages ON karo
Repo → **Settings → Pages** → Source: *Deploy from a branch* → Branch **main**, folder **/ (root)** → Save.
After 1–2 min your site is at `https://tryontechindia-code.github.io/tryon-website/`.
Hinglish: Settings → Pages → main + root → Save. 1–2 minute baad link mil jayega.

## Step 4 — Set your real URL (important for SEO)
Sitemap/canonical links use the placeholder `https://tryontechindia-code.github.io/Tryon-Technologies-India`.
- Easiest: in the repo use a find-and-replace in your editor over all files, replacing it with your real URL, **or**
- With Python: `cd tools && python3 build.py --site-url https://tryontechindia-code.github.io/tryon-website`
Also set `siteUrl` in `assets/js/config.js`.

## Step 5 — Edit `assets/js/config.js`
```
email: "tryontechindia@gmail.com",
whatsapp: "91XXXXXXXXXX",       // country code + number, no + or spaces -> shows WhatsApp button
formEndpoint: "",               // Formspree URL: contact form sends directly (else it opens the email app)
aiApiBase: "",                  // URL of your backend (optional)
siteUrl: "https://tryontechindia-code.github.io/tryon-website"
```
Formspree: sign up free at formspree.io → new form → paste its URL in `formEndpoint`.

## Step 6 — Optional
- **Custom domain:** Settings → Pages → Custom domain → `www.yourdomain.com`; add a DNS CNAME to `tryontechindia-code.github.io`; tick *Enforce HTTPS*. Then use the domain in `siteUrl` and rebuild.
- **Google Search Console:** the verification file `googlee485813ecd41d757.html` is included; add your site, verify, submit `sitemap.xml`.
- **AI chat:** deploy `backend/` on Render (see `backend/README.md`), keep the API key only on the server, put the URL in `aiApiBase`.
- **Add a language / strings:** edit `tools/strings.py` then `python3 mk_i18n.py`.
- **Testimonials / projects:** add approved entries in `config.js` (never invent client names).

## Troubleshooting
| Problem | Fix |
|---|---|
| 404 on the site | `index.html` not at repo root, or Pages not enabled |
| No CSS / images | Folder uploaded instead of its contents; check `assets/` exists at root |
| Old version shows | Wait 2 min, hard refresh (Ctrl+Shift+R) |
| Contact form opens email app | Normal until `formEndpoint` is set |
| Language not changing | Clear site data; choice is saved in the browser |

## Honest language notes
- Hindi, Gujarati, Spanish, French, Arabic (RTL): **menus, buttons, hero, forms, calculators, assistant are translated natively**. Long product/service descriptions stay English.
- German, Bengali, Japanese, Portuguese, Chinese, Italian, Russian: via Google automatic translation (needs internet).
