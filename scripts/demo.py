"""Run a fictional recruiter/application walkthrough using a real MCP client."""
import argparse
import asyncio
import json
from pathlib import Path
import sys
from fastmcp import Client
from fastmcp.client.transports import StdioTransport

ROOT = Path(__file__).resolve().parents[1]


def show(label, value):
    print(f'\n{label}\n{json.dumps(value, indent=2)}')


async def demo(endpoint: str | None):
    transport = endpoint or StdioTransport(
        command=sys.executable,
        args=['-m', 'portfolio_mcp'],
        cwd=str(ROOT),
        env={'PORTFOLIO_DATA_PATH': str(ROOT / 'data/portfolio.example.json'),
             'MCP_TRANSPORT': 'stdio'},
    )
    print('PortfolioMCP demo — fictional Alex Example; no personal website connection.')
    print('This client retrieves evidence. No LLM, scoring, or submission is involved.')
    async with Client(transport) as client:
        tools = await client.list_tools()
        show('1. Discover MCP tools', sorted(tool.name for tool in tools))
        profile = (await client.call_tool('get_profile')).structured_content
        if profile.get('name') != 'Alex Example':
            raise RuntimeError('Use the fictional example configuration for this demo.')
        show('2. Recruiter: professional overview', profile)
        show('3. Recruiter: education', (await client.call_tool('get_education')).structured_content)
        show('4. Recruiter: documented experience', (await client.call_tool('get_experience')).structured_content)
        show('5. Recruiter: Python project evidence',
             (await client.call_tool('get_projects', {'technology': 'pYtHoN'})).structured_content)
        show('6. Application preparation: configured programming languages',
             (await client.call_tool('get_skills', {'category': 'programming_languages'})).structured_content)
        show('7. Application preparation: resume source',
             (await client.call_tool('get_resume')).structured_content)
        show('8. Certification evidence', (await client.call_tool('get_certifications')).structured_content)
        show('9. Public contact information', (await client.call_tool('get_contact')).structured_content)
        show('10. Unknown project: empty result, no invented facts',
             (await client.call_tool('get_projects', {'project_id': 'unknown-project'})).structured_content)
    print('\nDemo complete. Example links are fictional, not verified live credentials.')
    print('An external AI client can use this evidence to draft text for human review.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--endpoint', help='Optional running demo HTTP endpoint; otherwise launch local stdio')
    args = parser.parse_args()
    asyncio.run(demo(args.endpoint))


if __name__ == '__main__':
    main()
