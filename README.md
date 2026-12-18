# ssm-cctv

Source for https://ssmcctv.com (Security Systems & More).

## Deployment

Pushing to `master` deploys the site through Cloudflare (static assets,
see `wrangler.jsonc`). Every file in this repo is served publicly, so keep
scripts, notes and anything private out of it.

- `_redirects`: old `.html` addresses and removed pages
- `404.html`: shown for addresses that don't exist
- `sitemap.xml`: list every public page here

## Local preview

Serve the folder with any static server, for example `python3 -m http.server`,
and open the page you are editing.
