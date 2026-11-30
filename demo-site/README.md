# Sample User portfolio

A plain personal portfolio for a fictional person named **Sample User**, built with
three application files and no frontend framework:

- `index.html`: profile, About, project, experience, education, skills, contact, and
  an optional Connect with AI section. All portfolio content is readable without JS.
- `styles.css`: light green-and-white layout, responsive styles, and typography.
- `script.js`: mobile navigation and endpoint copying.

## Preview

From the repository root:

```sh
python3.12 -m http.server 8080 --bind 127.0.0.1 --directory demo-site
```

Open http://127.0.0.1:8080. You can also open index.html directly. No build, package
installation, font download, or API key is needed. Clipboard functionality depends
on the browser context and has a manual-copy fallback.

## Customize

Edit the HTML to replace Sample User, Sample University, Sample Organization, skills,
project details, dates, and contact information with approved public information.
Replace all example.com and github.com/example links before publishing. The code
illustration is decorative; replace it with your own project image if desired.
Only claim achievements and qualifications you can support.

The website is a standalone sample and does not read or update the server's JSON.
If you connect a real MCP server, keep its configured portfolio and your website
consistent. The Python server's separate fictional example still uses Alex Example.

## Connect with AI

The optional expandable section demonstrates how a normal portfolio can display an
MCP endpoint. The localhost URL requires a separately running Python/Docker server;
it is not a public endpoint and the static website makes no MCP requests.
Replace it with the verified HTTPS URL for your own instance when deploying.

## Hosting

Upload this directory to a static host with no build step. Keep index.html,
styles.css, and script.js together. For GitHub Pages, enable GitHub Actions as the Pages publishing source, then run
**Publish portfolio demo** from the Actions tab. The included manual workflow
publishes only this directory. Rerun it after changing the portfolio; ordinary
pushes do not automatically publish the website. The Python MCP server requires
separate hosting.

This sample is not a product landing page or tool-testing dashboard. All names,
organizations, qualifications, and external links are illustrative placeholders.
