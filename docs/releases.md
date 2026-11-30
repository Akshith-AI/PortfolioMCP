# Releases

## v0.1.0

Initial open-source release of PortfolioMCP, a configurable, read-only professional
portfolio server with a fictional personal-website example.

### Included

- Eight MCP tools for profile, education, experience, skills, projects,
  certifications, resume, and contact.
- Pydantic-validated JSON, startup configuration, .env loading, and filtering.
- Local stdio and Streamable HTTP transports.
- Docker with a non-root user, read-only data mounting, and container verification.
- Automated tests and GitHub Actions CI.
- Plain HTML/CSS/JavaScript Sample User portfolio and manual GitHub Pages publishing.
- Configuration, GitHub deployment, website integration, and security guides.
- A Render Blueprint for an optional fictional MCP demo.

### Limits

All professional data is fictional. The website is a static example and does not
make MCP requests or keep itself synchronized with the server's JSON. The included
local endpoint requires a separately running server. A public HTTPS Python MCP
endpoint requires separate hosting. No authentication, private-data support, AI
model calls, or automated application submission is included.

### Validation

The test suite covers 29 cases. CI builds and invokes the Docker server. MCP
Inspector CLI acceptance covers discovery and tool calls over stdio and local HTTP;
this does not imply acceptance in every AI product or over a hosted HTTPS endpoint.
