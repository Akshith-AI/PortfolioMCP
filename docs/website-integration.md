# Add PortfolioMCP to any website

Your website advertises an MCP endpoint; the server runs separately. This works
with a static site, GitHub Pages, or an application framework. No chatbot widget,
API key, or backend change to the website is required.

## Before adding the section

1. Configure your own approved public JSON and deploy the MCP server using
   [the GitHub/deployment guide](github.md).
2. Verify the actual HTTPS endpoint with `scripts/verify_endpoint.py`.
3. Inspect your existing website's components, styles, build commands, and deployment
   settings. Reuse them and keep unrelated content unchanged.

Use a real endpoint such as `https://your-service.example.com/mcp`. The names below
are placeholders; replace them before publication. A localhost URL works only on
the computer running the demo.

## HTML example

Paste into the appropriate existing page and adapt styles to your site:

```html
<section aria-labelledby="connect-ai">
  <h2 id="connect-ai">Connect with AI</h2>
  <p>Use an MCP-compatible AI client to explore my public professional portfolio.</p>
  <code id="mcp-endpoint">https://YOUR-MCP-HOST/mcp</code>
  <button type="button" id="copy-mcp">Copy endpoint</button>
  <span id="copy-status" role="status"></span>
  <ol>
    <li>Open your AI client's MCP server connection settings.</li>
    <li>Select Streamable HTTP and paste the endpoint above.</li>
    <li>Connect, then ask about documented experience, skills, or projects.</li>
  </ol>
  <p>Client support and configuration vary. This server exposes public information
     without an API key; use a client that supports this connection type.</p>
  <a href="https://github.com/YOUR-USERNAME/PortfolioMCP">Source and setup</a>
</section>
<script>
  document.getElementById('copy-mcp').addEventListener('click', async () => {
    const endpoint = document.getElementById('mcp-endpoint').textContent.trim();
    const status = document.getElementById('copy-status');
    try {
      await navigator.clipboard.writeText(endpoint);
      status.textContent = 'Endpoint copied.';
    } catch {
      status.textContent = 'Select and copy the endpoint above.';
    }
  });
</script>
```

If your site's Content Security Policy blocks inline scripts, put the script in
its existing JavaScript bundle or approved external file. Clipboard copying works
in supported secure browser contexts; the displayed text remains a manual fallback.
This section makes no calls to the MCP endpoint, so it needs no CORS configuration.

## React and similar frameworks

Use the same content in an existing component. Store the endpoint in your normal
public site configuration. For React, use an `onClick` handler calling
`navigator.clipboard.writeText(endpoint)` and state for the status message rather
than adding document-level listeners or inline script tags. In a Next.js app-router
project, the clipboard interaction belongs in a client component. Keep the
endpoint visible even when clipboard access fails.

Do not expose deployment secrets through frontend environment variables. The MCP
endpoint itself is public and is safe to display.

## Publish the website change through GitHub

In your existing website checkout, create a branch, edit the appropriate page,
and run its normal checks. Replace the example filename below with your site's
actual changed files:

```sh
git switch -c add-portfolio-mcp
git add path/to/your/page.html
git commit -m "feat: add Connect with AI portfolio section"
git push -u origin add-portfolio-mcp
```

Open a pull request on GitHub and review the preview deployment if available.
After approval, merge using the website repository's normal workflow. If the site
uses GitHub Pages, its existing publishing source or Actions workflow handles the
website build. This does not deploy the Python MCP server.

## Verify the published result

- The displayed URL is your verified HTTPS endpoint, including `/mcp`.
- Copy works over HTTPS; the manual fallback and keyboard access work.
- The section fits mobile layouts and matches the site's styling.
- Source and setup links point to the intended repository.
- Your chosen MCP client discovers all eight tools using that endpoint.
- Existing website checks and unrelated functionality still pass.

The supplied snippet is an integration example, not a claim that any particular
website or third-party AI client has been tested.
