# Public release checklist

The reusable implementation uses fictional examples and is independent of any
personal website. A working local demo is not a hosted public service.

## Verified locally

- Pydantic portfolio validation and eight read-only MCP tools.
- Local stdio and Streamable HTTP connections.
- Docker image build, non-root runtime, custom read-only data mount.
- HTTP host/origin/body protections.
- Fictional walkthrough over stdio and Docker HTTP.

## Public onboarding verification

- 29 automated tests pass, including .env loading, explicit file selection, and
  environment-variable precedence.
- Example validation and dependency checks pass.
- Current default Docker image builds successfully.
- A separate image built with PORTFOLIO_FILE serving custom fictional public JSON
  passes all eight tool checks and technology filtering.
- Local documentation links resolve; .env is ignored by Git and excluded from images.
- GitHub publication, remote CI results, and public hosting are not yet verified.

## Before publishing a release

- Run all automated tests and example validation on Python 3.12.
- Build and verify the current Docker image.
- Review tracked files and Git history for private data and credentials.
- Push and confirm GitHub Actions passes.
- Review README, configuration, GitHub, and website integration guides.
- Choose a version and create a GitHub release when ready.

## Before advertising a public instance

- Review every field in the selected public JSON.
- Choose a host and confirm current costs and runtime compatibility.
- Configure HTTPS, explicit hosts/origins, and proxy rate limits.
- Verify all eight tools against expected data at the actual HTTPS URL.
- Test the desired MCP client; test the website copy button if a site links to it.

No public endpoint, release publication, or third-party AI-client acceptance is
implied by these local checks. The GitHub workflow validates and tests containers;
it does not deploy production hosting automatically.
