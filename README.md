# ABDXR — Independent Digital Practice

A lightweight, responsive static website for **ABDXR** (`abdxr.com`). Built with HTML, CSS and vanilla JavaScript. No build framework, package manager, backend or `.env` file is required to run the published site.

## Preview locally

From this folder, run:

```bash
python3 -m http.server 8000
```

On Windows, use `py -m http.server 8000`. Open `http://localhost:8000` in your browser. You can also open `index.html` directly, but a local server is recommended for a realistic preview.

## Project files

- `index.html` — homepage
- `about.html`, `services.html`, `projects.html`, `contact.html` — main pages
- `privacy.html`, `terms.html` — legal pages (review before launch)
- `assets/styles.css` — responsive visual system
- `assets/main.js` — contact form validation and email-draft behaviour
- `assets/favicon.svg` — site icon
- `build.py` — regenerates the HTML pages from the content defined in Python
- `CNAME` — custom domain for GitHub Pages
- `robots.txt`, `sitemap.xml` — basic search-engine discovery files

## Editing content

Edit page content in `build.py`, then run:

```bash
python3 build.py
```

Edit the design in `assets/styles.css`. Edit contact form behaviour in `assets/main.js`.

## Publish with GitHub Pages

1. Create a GitHub repository named `abdxr-website`.
2. Upload the contents of this folder to the repository root (not the enclosing ZIP file).
3. In the repository, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
5. Keep the `CNAME` file in the repository root. In the Pages custom-domain field, enter `abdxr.com` and save if GitHub asks.
6. At your domain registrar, configure the DNS records required by GitHub Pages for an apex domain. Follow GitHub's current Pages documentation rather than copying old or third-party IP instructions. If you use `www`, configure that hostname separately.
7. After DNS verification completes, enable **Enforce HTTPS** in Settings → Pages.

GitHub Pages serves static files only. This project has no database, server-side processing, admin dashboard or client portal.

## Contact form limitation

The form validates the fields and opens a pre-filled email draft addressed to `info@abdxr.com`. It does **not** send messages directly from the website or store submissions. The visitor must send the draft from their email app. A backend or form service would be needed for direct submissions.

## Before launch

- Replace or confirm the governing-law wording in `terms.html`; do not publish the placeholder as final legal advice.
- Have the Privacy Policy and Terms checked for the actual operator, hosting setup and applicable law.
- Confirm that `info@abdxr.com` is active and monitored.
- Test the contact flow on a phone and desktop.
- Confirm that your domain DNS is configured for the hosting provider you choose.

## Privacy and external resources

The site does not include analytics or advertising scripts and does not set cookies itself. Google Fonts are loaded from Google's servers, so visitors' browsers make requests to Google to retrieve the fonts. The hosting provider may also process routine server and connection data.
