# Security

PortfolioMCP serves public, read-only data. It has no authentication and is not a
private document store. Do not deploy private professional information, secrets,
credentials, confidential employment details, or sensitive identification.

Only reviewed public data belongs in the JSON file or a public GitHub repository.
An ignored .env file does not make information returned by the server private.
URLs are validated syntactically but not fetched or checked for privacy.

Use HTTPS, exact host/origin allowlists, and provider/proxy rate limits for public
HTTP instances. Keep dependencies updated and review logs before sharing them.
The server caps request size, deadline, and concurrency, but public-host abuse
controls remain an operator responsibility.

For a suspected vulnerability, use GitHub's private vulnerability reporting option
if it is enabled for the repository, or contact a maintainer privately using a
contact channel listed on their GitHub profile. Do not put exploit details,
credentials, or affected personal data in a public issue. No dedicated security
response address or response-time guarantee is established yet.
