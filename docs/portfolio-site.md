# Portfolio website

The repository root contains a static, responsive, infrastructure-first website. It has no runtime backend, third-party scripts, analytics or production API calls. Its service catalog is generated from the same structured data as the documentation charts.

## Preview and publish

- Open `index.html` from a local checkout, or run `python -m http.server` from the repository root and open the local preview URL shown by the command.
- To publish, review the changes on a separate branch first. In GitHub repository Settings → Pages, select **Deploy from a branch**, select the reviewed branch (or main after merging), and select **/ (root)**. GitHub displays the resulting Pages URL once the deployment succeeds. No automatic deployment or live-site change is made by this redesign.
- Link to the published Pages URL from the LinkedIn project, or link directly to the repository if you prefer the technical README.

## Maintain

`python tools/render_site.py` refreshes the generated service catalog and headline counts from public JSON data. `python tools/render_site.py --check` detects stale generated sections. `python tools/validate_docs.py` checks local links, public boundaries, visuals and catalog consistency. The existing CI secret-scanning step remains in place.

The site references existing diagram exports and canonical artwork, rather than copying the assets. The original source and publication restrictions still apply. The site makes no live health or performance claims.
