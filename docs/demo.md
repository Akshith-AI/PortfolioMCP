# Standalone fictional demo

Demonstrate PortfolioMCP using fictional Alex Example data. No personal website,
public hosting account, DNS changes, or AI subscription is needed.

## Run immediately with local stdio

After the README installation steps:

```sh
.venv/bin/python scripts/demo.py
```

The script launches its own MCP server, discovers all eight tools, retrieves
recruiter evidence and application-preparation facts, shows a case-insensitive
Python project query, and demonstrates an empty result for an unknown project.
It exits and stops its server automatically. No Docker or AI account is needed.

## Keep a demo endpoint running with Docker

```sh
docker compose up --build -d
.venv/bin/python scripts/verify_endpoint.py http://127.0.0.1:8000/mcp
.venv/bin/python scripts/demo.py --endpoint http://127.0.0.1:8000/mcp
```

Endpoint: `http://127.0.0.1:8000/mcp`. It is bound to your machine's loopback
interface. It is an MCP endpoint, not a webpage: opening it in a browser is not
a demonstration of a protocol connection. Use the walkthrough or an MCP client.
If port 8000 is occupied, stop the conflicting service or change the left-hand
port in compose.yaml and use that port in client URLs.

Stop the demo when finished:

```sh
docker compose down
```

## What the walkthrough demonstrates

| Workflow | Retrieved evidence |
| --- | --- |
| Recruiter | Alex Example's overview, education, internship, and Python project |
| Application preparation | Configured language skills and public resume fields |
| Additional sources | Certification and public contact fields |
| Missing information | Unknown project produces an empty list |

Every fact comes from `data/portfolio.example.json`. Links and resume text are
fictional placeholders. The demo does not fetch them or represent them as real
credentials. It does not call an LLM, tailor documents, evaluate a candidate,
or submit an application. The supplied agent prompts explain how an external AI
client could use the same tools; human review is required before any submission.

## Staged demo acceptance

1. Core server, schema, and tools: implemented and covered by automated tests.
2. Container runtime and endpoint verification: verified locally.
3. Fictional walkthrough: exercise both stdio and container HTTP.
4. Optional manual MCP Inspector or selected AI-client demonstration: user can
   connect the local endpoint; product-specific acceptance is still pending.

Custom deployments and website integration are optional. See the GitHub and
website guides when you are ready to share your own public portfolio.

## Verified locally

The stdio and Docker HTTP walkthroughs both completed successfully, with identical
output. The running container also passed the endpoint verifier for all eight
tools and technology filtering. Run Docker Compose to start your own local endpoint on port 8000.
