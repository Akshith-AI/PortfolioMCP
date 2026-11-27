"""Verify MCP discovery and all tools against expected, approved portfolio JSON."""
import argparse
import asyncio
from fastmcp import Client
from portfolio_mcp.repository import PortfolioRepository

TOOL_NAMES = {
    'get_profile', 'get_education', 'get_experience', 'get_skills',
    'get_projects', 'get_certifications', 'get_resume', 'get_contact',
}

async def verify(endpoint: str, repository: PortfolioRepository):
    # Retry only connection readiness. Once connected, any tool failure is fatal.
    for attempt in range(30):
        client = Client(endpoint, timeout=10)
        try:
            await client.__aenter__()
            break
        except Exception:
            if attempt == 29:
                raise RuntimeError('MCP endpoint did not become ready') from None
            await asyncio.sleep(1)
    try:
        names = {tool.name for tool in await client.list_tools()}
        if names != TOOL_NAMES:
            raise RuntimeError('Endpoint does not expose exactly the eight expected tools')
        for name in sorted(TOOL_NAMES):
            result = await client.call_tool(name, {})
            expected = getattr(repository, name)()
            if isinstance(expected, list):
                expected = {'result': expected}
            if result.structured_content != expected:
                raise RuntimeError(f'{name} returned unexpected portfolio information')
            print(f'PASS {name}')
        result = await client.call_tool('get_projects', {'technology': 'Python'})
        if result.structured_content != {'result': repository.get_projects(technology='Python')}:
            raise RuntimeError('Project filtering returned unexpected information')
        print('PASS technology filtering')
    finally:
        await client.__aexit__(None, None, None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('endpoint', help='HTTP(S) MCP endpoint to verify')
    parser.add_argument('--data', default='data/portfolio.example.json', help='Expected local portfolio JSON')
    args = parser.parse_args()
    asyncio.run(verify(args.endpoint, PortfolioRepository(args.data)))


if __name__ == '__main__':
    main()
