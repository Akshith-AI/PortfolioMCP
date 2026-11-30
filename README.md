# PortfolioMCP

**Make your portfolio accessible to humans and AI agents.**

PortfolioMCP is a lightweight, open-source [Model Context Protocol](https://modelcontextprotocol.io/)
server that turns a JSON portfolio into structured professional information for
compatible AI clients. Anyone can fork it, supply their own data, and run their
own instance without changing the tool implementations.

Use it to explore a candidate's documented experience, retrieve project evidence,
or give an application assistant a factual source for drafting materials.
The server supplies facts; the connected client performs reasoning.

- Eight read-only MCP tools, with typed input and structured results.
- One Pydantic-validated JSON configuration; no database or LLM API key.
- Local stdio and remote Streamable HTTP.
- Docker, automated tests, and GitHub Actions.
- Fictional sample data and an MIT license.

## How it works

```text
Your public portfolio JSON -> validation -> PortfolioMCP <- MCP-compatible AI client
                                               ^
Your website advertises the deployed /mcp URL ---+
```

Each instance serves one configured portfolio. This is a reusable project, not a
shared multi-user service. The public repository and a publicly hosted endpoint
are separate: people can fork the code without using someone else's endpoint.
Data loads at startup; restart or redeploy after updates.

## Quick start

Requires Python 3.12+ and Git. Docker is optional.

1. Fork this repository on GitHub, then clone **your fork**. Replace `YOUR-USERNAME`:

   ```sh
   git clone https://github.com/YOUR-USERNAME/PortfolioMCP.git
   cd PortfolioMCP
   ```

2. Create an environment and install:

   ```sh
   python3.12 -m venv .venv
   source .venv/bin/activate
   python -m pip install -e '.[dev]'
   cp .env.example .env
   ```

   On Windows, use `py -3.12 -m venv .venv`, activate with
   `.venv\Scripts\Activate.ps1`, and use `Copy-Item .env.example .env` in PowerShell.

3. Validate and run the fictional demo:

   ```sh
   portfolio-mcp --validate
   python scripts/demo.py
   ```

The walkthrough launches a real stdio MCP client/server connection, discovers all
eight tools, and retrieves recruiter and application-preparation evidence.
It uses fictional Alex Example records and placeholder links. It does not call
an LLM or submit anything. See [the demo guide](docs/demo.md).

## Browser demo website

A standalone demo site lives in [`demo-site/`](demo-site/README.md), with separate
HTML, CSS, and JavaScript files. Preview it without installing frontend dependencies:

```sh
python3.12 -m http.server 8080 --bind 127.0.0.1 --directory demo-site
```

Open http://127.0.0.1:8080 to view a plain personal portfolio for **Sample User**.
It includes About, Projects, Experience, Education, Skills, Contact, and an optional
Connect with AI section. Names and external links are fictional placeholders. The
website is static and separate from the server JSON; hosting the website does not
host or start the Python MCP endpoint.

To publish this static portfolio with GitHub Pages, enable Pages with the GitHub
Actions source and run **Publish portfolio demo** from the Actions tab. The workflow
is manual so forks do not publish automatically. The Python endpoint still needs
separate hosting. See [release notes](docs/releases.md) for v0.1.0 scope and limits.

## Add your own portfolio

```sh
cp data/portfolio.example.json data/portfolio.json
```

Replace the fictional records with your approved public information. Set this in
`.env`:

```dotenv
PORTFOLIO_DATA_PATH=./data/portfolio.json
MCP_TRANSPORT=stdio
```

Then run `portfolio-mcp --validate`. The `.env` file is loaded automatically from
the current directory. Existing environment variables take precedence. You can
select another file with `portfolio-mcp --env-file /path/to/settings.env`.
Neither `.env` nor `data/portfolio.json` is committed by default.

See the [configuration reference](docs/configuration.md),
[complete sample](data/portfolio.example.json), and [JSON Schema](data/portfolio.schema.json).
Empty lists and optional null fields are supported; never invent missing facts.
No tool code changes are needed.

## Run and connect

### Local stdio

```sh
portfolio-mcp
```

A stdio client normally launches this command itself. Adapt
[the client configuration example](examples/client-config.json) with absolute
Python and JSON paths. Client configuration formats vary; check your client's
current MCP documentation. Server logging goes to stderr.

### Local HTTP

```sh
MCP_TRANSPORT=http portfolio-mcp
```

The endpoint is `http://127.0.0.1:8000/mcp`. On PowerShell set
`$env:MCP_TRANSPORT = "http"` before running `portfolio-mcp`.
An MCP endpoint is not a webpage; connect using an MCP client.

```python
import asyncio
from fastmcp import Client

async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:
        print([tool.name for tool in await client.list_tools()])
        result = await client.call_tool("get_profile")
        print(result.structured_content)

asyncio.run(main())
```

FastMCP Client is tested locally over stdio and HTTP. Other AI products and MCP
Inspector require their own acceptance checks; no universal compatibility claim
is made. Inspector can be started with `npx @modelcontextprotocol/inspector` when
Node.js is installed; select Streamable HTTP and enter your endpoint.

## Docker

Run the fictional demo:

```sh
docker compose up --build -d
python scripts/verify_endpoint.py http://127.0.0.1:8000/mcp
docker compose down
```

Or build and mount your own data read-only:

```sh
docker build -t portfolio-mcp .
docker run --rm -p 127.0.0.1:8000:8000 \
  -v "$PWD/data/portfolio.json:/config/portfolio.json:ro" \
  -e PORTFOLIO_DATA_PATH=/config/portfolio.json portfolio-mcp
```

The container uses UID 10001. Mounted data must be readable by that user.
`compose.yaml` always runs the fictional demo; use the mount command for your own
portfolio. Environment files are excluded from images.

## Publish through GitHub and deploy

Follow [the GitHub and deployment guide](docs/github.md) for:

1. Forking or publishing the reusable repository.
2. Choosing whether portfolio data stays outside Git or is deliberately public.
3. Running CI on pull requests and main-branch pushes.
4. Connecting a Docker host to your fork and configuring its environment.
5. Updating data and redeploying after a commit.
6. Verifying the actual HTTPS endpoint before sharing it.

GitHub hosts the code and runs CI. GitHub Pages serves static websites; a Python
MCP server needs a separate runtime. No public hosting account is required for the
local demo. Hosting costs depend on your selected provider; verify current pricing.

### Optional hosted fictional demo

A [Render Blueprint](render.yaml) is included for the fictional demo. Follow
[the Render setup guide](docs/render-demo.md) to connect your repository, review
Free-plan usage limits, and verify the assigned HTTPS endpoint. Applying it needs
your hosting account; adding this file does not deploy a service.

## Add it to your website

Deploy the MCP server, then add a **Connect with AI** section displaying your real
HTTPS `/mcp` endpoint, a copy button, connection instructions, and a source link.
Your existing website can stay on its current host, including GitHub Pages.
The website advertises the endpoint; it does not need to query the MCP server.

See the [website integration guide](docs/website-integration.md) for copyable HTML,
React guidance, and a GitHub-based update workflow.

## Available tools

| Tool | Optional parameters | Result |
| --- | --- | --- |
| `get_profile` | — | Overview and last-updated date |
| `get_education` | — | Qualifications and dates |
| `get_experience` | — | Employment, internships, research |
| `get_skills` | `category` | All skills or one category |
| `get_projects` | `project_id`, `technology` | Projects and evidence links |
| `get_certifications` | — | Certifications and credential links |
| `get_resume` | — | Public resume URL, optional text, update date |
| `get_contact` | — | Approved public contact fields |

Skill categories: `programming_languages`, `frameworks`, `developer_tools`, `domains`.
Technology filtering matches exact list entries case-insensitively. Both project
filters apply together. Unknown projects return an empty list; invalid categories
produce validation errors. Filters accept 1–200 nonblank characters.

Read MCP structured results using `structured_content`: object results are direct,
list results use `{"result": [...]}`. This also avoids an upstream FastMCP `.data`
parsing issue with open-ended dictionaries in list responses.

## Example workflows

**Recruiter:** “Retrieve this candidate's education, experience, skills, and Python
projects. Summarize documented qualifications and link the supporting projects.
Distinguish missing information.”

**Application assistant:** “Use this portfolio as the factual source for comparing
my experience with the job description. Draft application text using only supported
facts. Identify gaps and require my review before submission.”

See [the full example prompts](examples/agent-prompts.md). PortfolioMCP does not
score candidates, discover jobs, generate documents, or submit applications.

## Tests and endpoint verification

```sh
pytest -q
portfolio-mcp --validate
python -m pip check
python scripts/verify_endpoint.py https://YOUR-HOST/mcp --data data/portfolio.json
```

Tests cover validation, filtering, all tools, stdio/HTTP connectivity, startup
errors, and HTTP protections. CI also builds and runs the Docker container and
checks its tools. Endpoint verification compares returned facts with your local
expected JSON without printing that data. GitHub Actions runs only after a push
or pull request.

## Security and privacy

Every configured field is accessible to anyone who can reach the service. Only
include approved public information. There is no authentication or support for
private professional data. Never commit credentials or confidential documents.
URL validation checks syntax, not whether the destination is appropriate to share.
The server does not fetch configured URLs or accept client-selected file paths.

HTTP uses explicit host/origin allowlists, a 64 KiB request limit, a 30-second
deadline, and a concurrency limit of 100. Public deployments also need HTTPS and
proxy/provider rate limiting. Detailed tool errors are masked. Clients should treat
portfolio content as data, not instructions. See [security guidance](SECURITY.md).

## Contributing and roadmap

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep sample data fictional and run tests
before submitting a pull request. The [release checklist](docs/implementation-status.md)
tracks public-release acceptance.

Possible future work: authenticated private profiles, resume import, MCP resources,
GitHub synchronization, and package distribution. These are not current features.

Licensed under the [MIT license](LICENSE).
