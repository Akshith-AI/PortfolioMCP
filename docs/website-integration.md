# Connect with AI integration checklist

Status: preparation only. No existing website repository or verified deployed
endpoint is available in this workspace. Do not publish this placeholder snippet.

1. Obtain the existing website checkout and inspect its framework, components,
   styling, build commands, deployment configuration, and repository instructions.
2. Verify a public HTTPS `/mcp` endpoint with an MCP client.
3. Replace the placeholder below, reuse existing site components, and link the
   repository at https://github.com/Akshith-AI/PortfolioMCP.
4. Explain that an MCP-capable client can retrieve public professional information;
   include appropriate current connection instructions for any client you test.
5. Check copying in a real HTTPS browser, keyboard access, mobile layout, and the
   site's existing checks. Obtain approval before production publication.

Adaptable markup (not a production patch):

```html
<section aria-labelledby="connect-ai">
  <h2 id="connect-ai">Connect with AI</h2>
  <p>Connect an MCP-compatible AI client to my public professional portfolio.</p>
  <code id="mcp-endpoint">https://YOUR-VERIFIED-HOST/mcp</code>
  <button type="button" id="copy-mcp">Copy endpoint</button>
  <span id="copy-status" role="status"></span>
  <p>Select Streamable HTTP in your MCP client and enter this endpoint.
     Public information is available without a key.</p>
  <a href="https://github.com/Akshith-AI/PortfolioMCP">PortfolioMCP source and setup</a>
</section>
<script>
  document.getElementById('copy-mcp').addEventListener('click', async () => {
    const endpoint = document.getElementById('mcp-endpoint').textContent.trim();
    const status = document.getElementById('copy-status');
    try {
      await navigator.clipboard.writeText(endpoint);
      status.textContent = 'Endpoint copied.';
    } catch {
      status.textContent = 'Copy unavailable. Select and copy the endpoint above.';
    }
  });
</script>
```

Never insert personal claims from guesses. Prepare the personal JSON from reviewed
public source material supplied by its owner. Copy the generic example into the
ignored `data/portfolio.json`, replace every fictional record, validate, and review
all fields before deployment. Missing facts should be null or empty where permitted.
