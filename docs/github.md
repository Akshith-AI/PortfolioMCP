# GitHub, public data, and deployment

## 1. Make your own copy

Fork PortfolioMCP using GitHub's Fork button, then clone your fork. Replace
YOUR-USERNAME with your account or organization:

```sh
git clone https://github.com/YOUR-USERNAME/PortfolioMCP.git
cd PortfolioMCP
```

Follow the README installation and validation steps. Keep this repository generic
if you are contributing upstream; use your fork or a separate repository for your
own deployment. No GitHub API token is required by the MCP server.

Maintainers publishing an existing local checkout can check `git remote -v`,
confirm it points to the intended GitHub repository, then run `git push -u origin main`.
Changing a repository's visibility is a separate GitHub setting. Review its files
and history before making it public. This guide does not publish anything itself.

## 2. Choose a data workflow

### Keep deployment data outside the repository

Use ignored `data/portfolio.json` locally. Supply it through a hosting provider's
file mount or other deployment configuration and set PORTFOLIO_DATA_PATH to the
mounted path. This keeps data out of Git, but **does not make it private when the
public MCP server exposes it**. The default Docker image otherwise serves the
fictional example.

### Version intentionally public data in your fork

Copy and edit a separate, explicitly named file:

```sh
cp data/portfolio.example.json data/portfolio.public.json
```

Set `.env` locally:

```dotenv
PORTFOLIO_DATA_PATH=./data/portfolio.public.json
```

Validate, review, then commit only the approved file:

```sh
portfolio-mcp --validate
git add data/portfolio.public.json
git commit -m "feat: configure public portfolio"
git push origin main
```

Unlike `portfolio.json`, `portfolio.public.json` is not ignored. It is readable in
your public GitHub history. Never put secrets or private information in it.

To include that file in a deployment image, use the supported build argument:

```sh
docker build --build-arg PORTFOLIO_FILE=data/portfolio.public.json -t portfolio-mcp .
```

The selected file is copied to `/app/data/portfolio.json` inside the image, which
is the image's default data path. Configure the same build argument on your host.
If the host cannot set build arguments, change Dockerfile's default
`ARG PORTFOLIO_FILE=...` in **your fork** to the approved public JSON path.
Do not remove .env exclusions or bake secrets into the image.

## 3. Validate your deployment data in GitHub Actions

The included workflow runs tests, validates the generic example, builds a demo
image, and checks all eight tools against its expected data. It runs on pull
requests and pushes to main.

In your deployment fork, add this step to the workflow so your own JSON is also
validated:

```yaml
      - name: Validate deployed public portfolio
        run: portfolio-mcp --validate
        env:
          PORTFOLIO_DATA_PATH: data/portfolio.public.json
```

Keep the generic demo build unchanged unless you also change the endpoint check's
`--data` argument to match your image's selected JSON. Otherwise a mismatch should
fail the check. Do not put secrets in the workflow. Repository environment and
secret settings belong in GitHub or your hosting provider, not tracked .env files.

## 4. Connect a hosting service to your fork

Select a Python/Docker host that supports a persistent HTTP service, HTTPS,
configurable environment variables, and Streamable HTTP. Confirm its current
pricing, resource limits, idle behavior, and any streaming restrictions before
creating a paid service. No provider or paid plan is required by this project.

In the hosting dashboard:

1. Connect your GitHub account and select the deployment fork and branch.
2. Choose Docker using the repository Dockerfile. If using public Git data, set
   build argument PORTFOLIO_FILE as above. Otherwise mount the reviewed data file.
3. Set the runtime variables below. Use the hostname assigned to your service.
4. Let the platform terminate HTTPS and route requests to its assigned PORT.
5. Deploy and run the endpoint verification command before sharing the URL.

Example runtime settings (replace placeholders):

```dotenv
MCP_TRANSPORT=http
MCP_HOST=0.0.0.0
PORTFOLIO_DATA_PATH=/app/data/portfolio.json
LOG_LEVEL=INFO
MCP_ALLOWED_HOSTS=your-service.example.com
MCP_ALLOWED_ORIGINS=https://your-site.example.com
```

Use the platform's PORT value; it overrides MCP_PORT. Do not set a local fixed PORT
unless the host requires one. Native MCP clients need no Origin header; browser
origins, when present, must be in the exact allowlist. Browser CORS is not enabled
by default. A website that only displays/copies an endpoint requires no MCP CORS.

The container listens on 0.0.0.0; the local demo's loopback port binding is not a
production ingress configuration. Route `/mcp`, preserve Host and MCP headers,
and support POST plus the protocol's other HTTP methods. Configure a 64 KiB body
limit, 30-second request deadline, and basic rate limiting at the provider/proxy.
There is no `/health` route: use TCP readiness or a real MCP initialization request.

```sh
python scripts/verify_endpoint.py https://your-service.example.com/mcp \
  --data data/portfolio.public.json
```

For mounted data, pass the corresponding local file to `--data` instead. A success
checks discovery, all eight tool outputs, and technology filtering. Local tests do
not establish HTTPS or remote-client acceptance for your own deployment.

## 5. Link the endpoint from your website

Follow [website integration](website-integration.md). The website can be in a
separate GitHub repository with independent hosting. Never advertise localhost
as your public endpoint: it refers to each visitor's own computer.

GitHub Pages is a static website host and cannot run this Python service. It can
host the website section that links to a separately hosted MCP endpoint.
See [GitHub's Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages).

## 6. Maintain the data

Edit the approved JSON, update last_updated, validate, run tests, commit and push.
If the provider supports GitHub-triggered deployments, enable its branch deployment
setting; otherwise redeploy manually. The included workflow validates changes but
does not automatically provision or deploy a production service. Inspect deployment
logs and rerun the endpoint verifier after every update. Data loads once at startup.

If your website repository is separate, update its endpoint only when the service
URL changes. Keep the reusable core independent of personal websites.
