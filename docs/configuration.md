# Configuration reference

## Portfolio JSON

See [the complete example](../data/portfolio.example.json) and
[generated JSON Schema](../data/portfolio.schema.json). Unknown fields are rejected.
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

## Environment files

Copy `.env.example` to `.env` and edit it. The CLI loads only `.env` in your current
working directory, without searching parent directories. Use
`portfolio-mcp --env-file /absolute/path/settings.env` to choose another file.
Relative portfolio paths are always relative to your process working directory,
including when an environment file is selected elsewhere. Use absolute paths for
MCP clients launched outside the repository. Shell and hosting environment
variables take precedence over file values. No API keys are needed.

| Variable | Default | Purpose |
| --- | --- | --- |
| `PORTFOLIO_DATA_PATH` | `data/portfolio.example.json` | Startup JSON file |
| `MCP_TRANSPORT` | `stdio` | `stdio`, `http`, or `streamable-http` |
| `MCP_HOST` | `127.0.0.1` | HTTP bind address |
| `MCP_PORT` | `8000` | HTTP port |
| `PORT` | unset | Hosting-provider port; overrides MCP_PORT |
| `LOG_LEVEL` | `INFO` | DEBUG, INFO, WARNING, ERROR, CRITICAL |
| `MCP_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Exact hostnames, comma separated; no scheme, port, or wildcard |
| `MCP_ALLOWED_ORIGINS` | `http://localhost:8000,http://127.0.0.1:8000` | Exact browser origins, comma separated; no trailing slash |

Set transport to `http` and host to `0.0.0.0` for public deployment. Set allowlists
to your actual endpoint host and approved browser origins. Requests without an
Origin header are accepted when their Host is allowed. An empty origin list rejects
all requests containing Origin. CORS access for browser-side MCP clients is not
provided by default; the website copy button does not need it.

The Docker image defaults to HTTP, 0.0.0.0, port 8000, and
`PORTFOLIO_DATA_PATH=/app/data/portfolio.json`. Docker does not receive your host
.env automatically: use `-e` or provider settings. Do not pass a local stdio .env
unchanged to a public container. `compose.yaml` is a fixed fictional demo;
it does not use PORTFOLIO_DATA_PATH from your host .env to select data.

Only .env.example is versioned. Keep environment-specific files out of Git and
Docker build contexts. For professional information, use one of the data workflows
in [the GitHub guide](github.md).
