# Vercel setup for AI Skill Library

The public release is read-only. The production branch is `main`. Vercel serves the checked-in files under `site/dist/` using the root `vercel.json`. Keep API handlers, credentials and workspace services out of the release. The root `.vercelignore` restricts uploads to the static output and its configuration.

## Deploy the repository when ready

1. Review the template and make any desired design changes.
2. Run `python3 site/build.py` to regenerate the static data from reports/ and catalog/skills.json.
3. Run `python3 -m unittest discover -s tests -v`.
4. Commit and push the reviewed changes when you are ready for Git-based deployment.
5. Import the repository into Vercel, with Framework Preset **Other** and Root Directory at the repository root (`.`).
6. The root `vercel.json` sets Output Directory to `site/dist`, with empty build and installation commands. Generated assets are already included, so the Vercel build does not require Python, Node packages or credentials.
7. Review the intended account and project, then deploy.

Vercel serves the checked-in static output. After editing reports or catalogue data, run the local generator and include its data.js output in your commit. The [daily star collector](WEBSITE.md#skill-card-star-counts) publishes to a separate GitHub data branch. Routine star updates reach the production website through that feed.

## Verify an automatic deployment

Run `node --test tests/test_library_ui.cjs tests/test_browser_import.cjs` before release. In Vercel, check that the production domain points at the intended commit. Verify that the homepage has `data-catalogue="read-only"`, the catalogue search runs locally, and both `/api/ask` and `/v1/session` return 404. If verification fails, restore the last verified read-only deployment before accepting traffic.

## Behavior after deployment

- Hash routes work without server rewrites.
- All reports and skills are included at build time.
- Task search runs in the browser. The email revision is a fixed example.
- Old draft links show reports. Setup guides and package downloads remain available without folder access.

- Clipboard copy requires the normal secure browser context, which Vercel provides over HTTPS.
- The template does not add a login gate. Choose access settings separately when you deploy.

The setup needs no runtime secrets. Deployment status is recorded separately after the platform confirms a successful build.
