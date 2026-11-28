# Contributing

Fork the repository and create a focused branch for your change. Use Python 3.12
and install with `python -m pip install -e '.[dev]'` inside a virtual environment.

Before opening a pull request:

```sh
pytest -q
portfolio-mcp --validate
python -m pip check
```

For container-related changes, build the image and run the endpoint check as shown
in README. Keep sample and test data fictional. Do not include .env files, resumes,
credentials, or anyone's personal deployment data in an upstream contribution.
Use your own fork for a personalized instance.

Keep V1's eight read-only tools and single-JSON architecture. Document schema,
configuration, or response changes, and add meaningful tests for changed behavior.
Update generated JSON Schema when changing models:

```sh
python -c "import json; from portfolio_mcp.models import PortfolioData; print(json.dumps(PortfolioData.model_json_schema(), indent=2))" > data/portfolio.schema.json
```

Describe the problem, final behavior, and validation in your pull request. The
GitHub Actions workflow must pass before merging. Contributions use the project's
MIT license.
