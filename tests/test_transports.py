import os
from pathlib import Path
import socket
import subprocess
import sys
import asyncio
import pytest
import httpx
from fastmcp import Client
from fastmcp.client.transports import StdioTransport
from portfolio_mcp.http import create_http_app
from portfolio_mcp.server import create_server

ROOT = Path(__file__).resolve().parents[1]

async def test_stdio():
    transport = StdioTransport(command=sys.executable, args=['-m', 'portfolio_mcp'], cwd=str(ROOT),
                               env={'PORTFOLIO_DATA_PATH': str(ROOT / 'data/portfolio.example.json'), 'MCP_TRANSPORT': 'stdio'})
    async with Client(transport) as client:
        assert len(await client.list_tools()) == 8
        assert (await client.call_tool('get_profile')).data['name'] == 'Alex Example'

async def test_http():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    env = {**os.environ, 'MCP_TRANSPORT': 'http', 'MCP_HOST': '127.0.0.1', 'PORT': str(port),
           'PORTFOLIO_DATA_PATH': str(ROOT / 'data/portfolio.example.json')}
    proc = subprocess.Popen([sys.executable, '-m', 'portfolio_mcp'], cwd=ROOT, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        async with httpx.AsyncClient() as http:
            for _ in range(100):
                if proc.poll() is not None: pytest.fail('HTTP server exited')
                try:
                    await http.get(f'http://127.0.0.1:{port}/mcp')
                    break
                except httpx.ConnectError: await asyncio.sleep(.1)
            else: pytest.fail('HTTP server did not become ready')
        async with Client(f'http://127.0.0.1:{port}/mcp') as client:
            assert len(await client.list_tools()) == 8
            assert (await client.call_tool('get_resume')).data['url'].endswith('resume.pdf')
    finally:
        proc.terminate()
        proc.wait(timeout=10)

async def test_http_boundary(repo):
    transport = httpx.ASGITransport(app=create_http_app(create_server(repo)))
    async with httpx.AsyncClient(transport=transport, base_url='http://localhost') as client:
        assert (await client.post('/mcp', headers={'origin': 'https://evil.example'})).status_code == 403
        assert (await client.post('/mcp', headers={'host': 'evil.example'})).status_code == 400
        assert (await client.post('/mcp', content=b'x' * 65537)).status_code == 413

@pytest.mark.parametrize('env', [{'MCP_TRANSPORT': 'sse'}, {'MCP_TRANSPORT': 'http', 'PORT': 'bad'}, {'LOG_LEVEL': 'unknown'}])
def test_bad_startup(env):
    result = subprocess.run([sys.executable, '-m', 'portfolio_mcp'], cwd=ROOT,
                            env={**os.environ, **env}, capture_output=True, timeout=15)
    assert result.returncode == 2
    assert b'Configuration error:' in result.stderr
    assert b'Traceback' not in result.stderr
