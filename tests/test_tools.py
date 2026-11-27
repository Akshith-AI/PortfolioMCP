import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError
from portfolio_mcp.server import create_server

async def test_all_tools(repo):
    async with Client(create_server(repo)) as client:
        tools = await client.list_tools()
        assert {t.name for t in tools} == {'get_' + s for s in ['profile', 'education', 'experience', 'skills', 'projects', 'certifications', 'resume', 'contact']}
        for tool in tools:
            result = await client.call_tool(tool.name, {})
            expected = getattr(repo, tool.name)()
            assert result.structured_content == ({'result': expected} if isinstance(expected, list) else expected)
            assert tool.annotations.readOnlyHint
        result = await client.call_tool('get_projects', {'technology': 'PYTHON'})
        assert result.structured_content == {'result': repo.get_projects(technology='Python')}
        with pytest.raises(ToolError):
            await client.call_tool('get_skills', {'category': 'unknown'})
        with pytest.raises(ToolError):
            await client.call_tool('get_projects', {'technology': ''})
        assert (await client.call_tool('get_projects', {'project_id': 'absent'})).structured_content == {'result': []}

async def test_empty_optional_sections(data, tmp_path):
    import json
    from portfolio_mcp.repository import PortfolioRepository
    for key in ['education', 'experience', 'projects', 'certifications']:
        data[key] = []
    data['contact'] = {}
    data['resume']['text'] = None
    path = tmp_path / 'portfolio.json'
    path.write_text(json.dumps(data))
    repository = PortfolioRepository(path)
    async with Client(create_server(repository)) as client:
        for key in ['education', 'experience', 'projects', 'certifications']:
            assert (await client.call_tool('get_' + key)).structured_content == {'result': []}
        assert (await client.call_tool('get_contact')).structured_content['email'] is None
        assert (await client.call_tool('get_resume')).structured_content['text'] is None
