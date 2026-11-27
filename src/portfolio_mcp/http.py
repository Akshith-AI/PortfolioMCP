"""Small HTTP boundary: explicit hosts/origins, body limit, request deadline."""
import asyncio
import os
from urllib.parse import urlsplit
import uvicorn
from starlette.middleware import Middleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import PlainTextResponse
from .repository import ConfigurationError

class RequestGuard:
    def __init__(self, app, origins: list[str]):
        self.app, self.origins = app, origins

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http':
            return await self.app(scope, receive, send)
        headers = dict(scope['headers'])
        origin = headers.get(b'origin')
        if origin is not None and origin.decode('latin-1') not in self.origins:
            return await PlainTextResponse('Origin not allowed', 403)(scope, receive, send)
        started = False
        async def tracked_send(message):
            nonlocal started
            if message['type'] == 'http.response.start':
                started = True
            await send(message)
        async def process():
            body = bytearray()
            while True:
                message = await receive()
                if message['type'] == 'http.disconnect':
                    return
                body.extend(message.get('body', b''))
                if len(body) > 65536:
                    return await PlainTextResponse('Request too large', 413)(scope, receive, send)
                if not message.get('more_body', False):
                    break
            delivered = False
            async def buffered_receive():
                nonlocal delivered
                if not delivered:
                    delivered = True
                    return {'type': 'http.request', 'body': bytes(body), 'more_body': False}
                return await receive()
            await self.app(scope, buffered_receive, tracked_send)
        try:
            await asyncio.wait_for(process(), timeout=30)
        except TimeoutError:
            if not started:
                await PlainTextResponse('Request timed out', 408)(scope, receive, send)


def create_http_app(server):
    hosts = [h.strip() for h in os.getenv('MCP_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',') if h.strip()]
    origins = [o.strip() for o in os.getenv('MCP_ALLOWED_ORIGINS', 'http://localhost:8000,http://127.0.0.1:8000').split(',') if o.strip()]
    if not hosts or any('*' in h or '/' in h or ':' in h for h in hosts):
        raise ConfigurationError('MCP_ALLOWED_HOSTS must contain explicit hostnames without schemes or ports')
    for origin in origins:
        try:
            parsed = urlsplit(origin)
        except ValueError:
            raise ConfigurationError('Invalid MCP_ALLOWED_ORIGINS value') from None
        if parsed.scheme not in {'http', 'https'} or not parsed.hostname or parsed.path or parsed.query or parsed.fragment or parsed.username:
            raise ConfigurationError('MCP_ALLOWED_ORIGINS must contain exact HTTP(S) origins without trailing slashes')
    return server.http_app(path='/mcp', stateless_http=True, json_response=True, middleware=[
        Middleware(TrustedHostMiddleware, allowed_hosts=hosts),
        Middleware(RequestGuard, origins=origins),
    ])


def serve_http(server, host: str, port: int, level: str):
    uvicorn.run(create_http_app(server), host=host, port=port, log_level=level.lower(),
                timeout_keep_alive=5, limit_concurrency=100, access_log=False)
