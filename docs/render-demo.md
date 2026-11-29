# Host the fictional demo on Render

The included `render.yaml` defines one Docker web service on Render's Free compute
plan. It always serves the fictional example, uses Render's assigned HTTPS hostname
for exact host/origin allowlists, and requests automatic deployments after CI checks
pass. It does not configure any personal website, custom domain, database, or paid
compute. The service is not deployed just by committing this file.

## Account setup and deployment

1. Sign in to your Render account. If you need a new account, complete its signup
   and terms yourself. Check workspace billing and usage limits before applying.
2. Connect Render to the GitHub repository through its normal GitHub connection.
   If the repository is private, grant access to this repository only where possible.
3. Choose **New → Blueprint**, select the repository and branch, and use the root
   `render.yaml`. Review the proposed service and ensure its plan is **Free**.
4. Apply the Blueprint and wait for its first deployment to finish. No API key is
   required by PortfolioMCP. Do not copy GitHub credentials into environment variables.
5. Find the service's assigned URL. The MCP endpoint is that HTTPS URL plus `/mcp`.
   If you rename the service in YAML, update both self-reference names too.
6. Verify against the fictional data:

   ```sh
   python scripts/verify_endpoint.py https://YOUR-SERVICE.onrender.com/mcp
   python scripts/demo.py --endpoint https://YOUR-SERVICE.onrender.com/mcp
   ```

A TCP readiness check is used when no HTTP health path is supplied. Do not use
`/mcp` as a plain GET health check. Publishing the demo does not require making the
source repository public, but people cannot fork a private repository without access.
Repository visibility remains a separate owner decision.

## Free-plan limits and cost review

Render currently documents idle spin-down after 15 minutes and roughly a minute
to wake. That can cause an MCP client's first connection to time out: wait for the
service to wake and reconnect. Free instance hours are shared across the workspace;
exhausting them suspends Free services. These limits make this suitable for a demo,
not an always-available production endpoint.

Free compute does not guarantee every workspace charge is zero. Bandwidth and build
usage can incur overages when a payment method exists. Review the workspace's usage
and spend controls; do not enable paid upgrades or overages without approving the
costs. No service has been provisioned and no hosting costs have been incurred by
preparing this configuration.

## Before sharing the endpoint

- Confirm deployment is Live and the HTTPS verifier passes for all eight tools.
- Test a remote MCP client and record the tested client/version.
- Review provider/proxy rate limiting; the app already caps bodies and deadlines.
- Share only the actual verified URL. No public URL is recorded here in advance.
- To take the demo offline, suspend or delete its service in Render; GitHub source
  and the local demo are separate.

Sources: [Render Free service limits](https://render.com/docs/free),
[Blueprint specification](https://render.com/docs/blueprint-spec), and
[default environment variables](https://render.com/docs/environment-variables).
