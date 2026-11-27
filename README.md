# PortfolioMCP

Make your portfolio accessible to humans and AI agents.

PortfolioMCP is an MIT-licensed Python MCP server exposing eight read-only tools
from one validated JSON file. Resumes and websites scatter professional facts;
this project gives compatible clients a structured source of truth without a
database, LLM API, scraper, or application bot. All included people and credentials
are fictional examples.

## Architecture and features

```text
Recruiter / job application AI client
                 | MCP (stdio or Streamable HTTP)
                 v
       FastMCP tools -> PortfolioRepository -> Pydantic -> JSON

Personal website -> advertises the deployed MCP endpoint
```

Data loads once at startup. Restart/redeploy after changes. The repository returns
detached JSON-compatible data; tools never modify files or fetch URLs. Clients
perform reasoning and generate application materials. There are no hiring scores,
application submissions, authentication, or private-data features.

## Prerequisites and installation

Python 3.12+, Git; Docker is optional. From a clone of your fork:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
cp data/portfolio.example.json data/portfolio.json
export PORTFOLIO_DATA_PATH="$PWD/data/portfolio.json"
portfolio-mcp --validate
portfolio-mcp
```

Replace fictional data with information you explicitly approve for public use.
`data/portfolio.json` is ignored by Git. Store personal deployment data in your own
repository or mount it at deployment. No tool code changes are needed.
`.env.example` documents variables; the application **does not automatically load
.env files**. Export variables in your shell or configure them with your host.
The default data path is relative to the process working directory, so MCP client
configurations should use absolute paths.

## Portfolio JSON configuration

See [the complete example](data/portfolio.example.json) and
[generated JSON Schema](data/portfolio.schema.json). Unknown fields are rejected.
All top-level sections are required, even when a list is empty.

| Section | Fields and rules |
| --- | --- |
| Metadata | `schema_version`: `"1.0"`; `last_updated`: `YYYY-MM-DD` |
| `profile` | Required `name`, `headline`, `summary`; optional nullable `location`, `website`, `github`, `linkedin` |
| `education[]` | Required `institution`, `degree`, `field_of_study`, `start_date`, `status`; optional `minors` list and nullable `end_date` |
| `experience[]` | Required `organization`, `title`, `employment_type`, `start_date`, `description`; optional `achievements`, `technologies`, nullable `end_date` |
| `skills` | `programming_languages`, `frameworks`, `developer_tools`, `domains`; each defaults to an empty string list |
| `projects[]` | Required unique lowercase hyphenated `id`, `name`, `description`, `status`; optional `technologies`, `highlights`, nullable `repository_url`, `demo_url` |
| `certifications[]` | Required `name`, `issuer`, `issue_date`; nullable `credential_url` |
| `resume` | Required `last_updated`; optional nullable `url`, `text`, at least one must contain content |
| `contact` | Optional nullable `email`, `website`, `github`, `linkedin` |

Month fields use `YYYY-MM` with months 01–12. End dates cannot precede start dates.
Education statuses: `in_progress`, `completed`, `incomplete`. Project statuses:
`planned`, `in_progress`, `completed`, `archived`. URLs must be HTTP(S), emails must
be valid, and non-null text cannot be blank. Pydantic normalizes URLs (for example,
a bare website hostname receives a trailing slash). Unknown/missing information
remains null or empty; never invent it. Resume URLs are returned, never downloaded.

## Available tools

| Tool | Parameters | Result |
| --- | --- | --- |
| `get_profile` | None | Profile plus last-updated date |
| `get_education` | None | Education list |
| `get_experience` | None | Experience list |
| `get_skills` | Optional `category` | All categories or requested category |
| `get_projects` | Optional `project_id`, `technology` | Filtered project list |
| `get_certifications` | None | Certification list |
| `get_resume` | None | Public URL, optional text, update date |
| `get_contact` | None | Public contact fields |

Technology matching is case-insensitive exact membership, not fuzzy matching.
Both filters apply together. Filters must contain 1–200 nonblank characters.
Unsupported categories fail validation. No matches return an empty list.
FastMCP wraps list outputs in MCP structured content as `{"result": [...]}`;
object outputs are returned directly. For generic programmatic clients, read
`result.structured_content`; FastMCP's `.data` convenience parsing of open-ended
list dictionaries can create empty dynamic models in the pinned framework version.

## Local execution and configuration

`portfolio-mcp` and `python -m portfolio_mcp` are equivalent.
`--validate` validates the data and exits without starting a transport.

| Variable | Default | Purpose |
| --- | --- | --- |
| `PORTFOLIO_DATA_PATH` | `data/portfolio.example.json` | Startup JSON file |
| `MCP_TRANSPORT` | `stdio` | `stdio`, `http`, or `streamable-http` |
| `MCP_HOST` | `127.0.0.1` | HTTP bind address |
| `MCP_PORT` | `8000` | HTTP port |
| `PORT` | unset | Overrides MCP_PORT for hosting platforms |
| `LOG_LEVEL` | `INFO` | DEBUG, INFO, WARNING, ERROR, CRITICAL |
| `MCP_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated exact hostnames, no ports or wildcards |
| `MCP_ALLOWED_ORIGINS` | `http://localhost:8000,http://127.0.0.1:8000` | Exact allowed browser origins; no trailing slash |

```sh
MCP_TRANSPORT=http portfolio-mcp
# Connect at http://127.0.0.1:8000/mcp
```

Logging and startup errors go to stderr, preserving stdio protocol output.
Invalid data prevents startup; configuration errors omit file paths and data.

## MCP client connection

[client-config.json](examples/client-config.json) is a local stdio configuration
example: replace executable and data paths with absolute paths. Confirm your
client's current configuration format; JSON conventions are not universal.
No keys or passwords are required for this intentionally public server.

The FastMCP client is tested against the server in memory, over stdio, and over
local HTTP. To use an already running HTTP instance:

```python
import asyncio
from fastmcp import Client

async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:
        print([tool.name for tool in await client.list_tools()])
        print((await client.call_tool("get_profile")).structured_content)

asyncio.run(main())
```

For manual MCP Inspector verification, run `npx @modelcontextprotocol/inspector`
(requires Node.js), select Streamable HTTP, and enter the endpoint. Discover all
eight tools and call profile, skills, projects, and resume. Inspector and third-party
AI products have not been acceptance-tested in this workspace; no blanket client
compatibility or subscription claims are made. Repeat these checks after deployment.

## Recruiter and job application use cases

Recruiters can retrieve documented experience and project evidence, then ask their
AI client to summarize qualifications and suggest interview questions.
Application assistants can compare retrieved facts with a user-supplied job
listing and draft tailored materials for human review.

See [complete agent prompts](examples/agent-prompts.md). Try “Which projects use
Python?” or “Retrieve my resume and identify supported qualifications for this job.”
These are example workflows, not claims of completed third-party AI demonstrations.
Only the external client generates materials or reasons about a role.

## Docker execution

```sh
docker build -t portfolio-mcp .
docker run --rm -p 127.0.0.1:8000:8000 portfolio-mcp
```

Custom data, mounted read-only:

```sh
docker run --rm -p 127.0.0.1:8000:8000 \
  -v "$PWD/data/portfolio.json:/config/portfolio.json:ro" \
  -e PORTFOLIO_DATA_PATH=/config/portfolio.json portfolio-mcp
```

The container runs as UID 10001. Ensure mounted JSON is readable by that user.
The image defaults to HTTP on port 8000 and binds 0.0.0.0 inside the container.
Use `-e PORT=...` and matching port mapping if needed. Personal data, .env files,
and development environments are excluded from the build context.

## Remote deployment

Use any Docker/Python host supporting long-lived ASGI processes and HTTPS. No
provider was selected or provisioned and no hosting cost was incurred. Verify
current provider pricing, quotas, idle behavior, and Streamable HTTP support before
purchasing. This repository does not assume permanent free hosting.

1. Build the image above, or install the package on Python 3.12.
2. Supply reviewed public data; set `PORTFOLIO_DATA_PATH` to its mounted path.
3. Set `MCP_TRANSPORT=http`, `MCP_HOST=0.0.0.0`, and provider-assigned `PORT`.
4. Set `MCP_ALLOWED_HOSTS` to the actual endpoint hostname (no scheme/port).
5. Set `MCP_ALLOWED_ORIGINS` to exact approved HTTPS browser origins. An empty
   value rejects every request with an Origin header; native clients without one
   can still connect. Browser CORS support is not enabled by default.
6. Terminate HTTPS at the platform/reverse proxy; route `/mcp` to this service.
   Preserve Host and MCP headers and allow POST, GET, DELETE, and streaming.
7. Configure proxy rate limiting, a 64 KiB body cap, and a 30-second request deadline.
   The application also enforces body/deadline/concurrency limits.
8. Verify tool discovery and invocation using the HTTPS URL before advertising it.

No health URL is provided. Use a TCP health check or a real MCP initialize request;
a plain GET to `/mcp` is not an application readiness test. Custom DNS is optional.
For updates: edit data, validate, commit/push in your deployment repository, run CI,
and restart/redeploy. Startup-loaded data does not hot reload.

## Website integration

The existing AkshithSam.com website repository and live hosting account are not
attached here. No production website edits have been made. Once an endpoint is
verified, follow [the integration checklist](docs/website-integration.md), adapting
the snippet to the website's existing components and style. Do not advertise a
placeholder as a working endpoint. Personal publication and production website
changes require approval under the supplied implementation plan.

## Testing and validation

```sh
python -m pip install -e '.[dev]'
pytest -q
portfolio-mcp --validate
python -m pip check
```

Tests exercise schema failures, empty/optional data, repository filtering, all eight
MCP tools, malformed tool input, detached data, startup failures, real stdio and
loopback HTTP connections, and HTTP host/origin/body protections. Tests do not
require external services or paid APIs. CI on main pushes and pull requests runs
Python 3.12 tests, example validation, and a Docker build plus live container tool checks. CI results are only
available after a push; a local commit does not execute GitHub Actions.

## Security and privacy

Every configured field is public. Review JSON and resume text before deploying.
Never include credentials, personal addresses, identification, immigration files,
private repository links, or confidential employer information. URL validation
checks syntax, not whether a destination is public or approved. The service does
not fetch URLs, access arbitrary client-supplied files, execute shell commands,
or offer write tools. Local stdio clients receive only configured professional data.

HTTP requests are limited to 64 KiB and 30 seconds, with 100 concurrent requests
at the server. Exact hosts/origins are enforced; HTTPS and rate limiting remain
hosting responsibilities. Avoid wildcard allowlists. There is no custom auth:
do not deploy private data here. Detailed tool exceptions are masked. Do not enable
verbose production logs without reviewing your platform's logging behavior.
Connected clients must treat professional content as data, never as instructions.

## Contributing, license, and roadmap

Use Python 3.12, keep the eight-tool V1 scope, use fictional test data, and run the
checks above before a pull request. Keep dependency updates and schema changes
explicit. This project uses the [MIT license](LICENSE).

Future possibilities include authenticated private profiles, GitHub sync,
resume import, MCP resources/prompts, package distribution, and deployment
templates. These are not implemented V1 features.

## Endpoint acceptance check

After starting the container or deploying, verify discovery, all eight tool results,
and technology filtering against the expected local data:

```sh
python scripts/verify_endpoint.py http://127.0.0.1:8000/mcp
# For your own data and deployed endpoint:
python scripts/verify_endpoint.py https://YOUR-HOST/mcp --data data/portfolio.json
```

The checker retries connection readiness, then fails if tools or configured facts
differ. It does not print returned professional data. See [implementation stages](docs/stages.md)
for the remaining personal configuration, deployment, website, and acceptance work.

## Implementation status and reference documentation

See [the implementation report](docs/implementation-status.md) for verified results
and remaining deployment steps. The implementation follows the official
[FastMCP server guide](https://gofastmcp.com/deployment/running-server),
[FastMCP client guide](https://gofastmcp.com/clients/client), and
[MCP transport security guidance](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports).
The package pins FastMCP 2.14.7; newer documentation may describe features that
are not available in this version. Protocol behavior is supplied by the installed
MCP SDK, rather than a handwritten protocol implementation.
