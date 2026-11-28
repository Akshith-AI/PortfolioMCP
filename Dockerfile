FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
COPY data/portfolio.example.json ./data/portfolio.example.json
ARG PORTFOLIO_FILE=data/portfolio.example.json
COPY ${PORTFOLIO_FILE} ./data/portfolio.json
RUN pip install . && useradd --create-home --uid 10001 portfolio
USER portfolio
ENV PORTFOLIO_DATA_PATH=/app/data/portfolio.json MCP_TRANSPORT=http MCP_HOST=0.0.0.0 MCP_PORT=8000
EXPOSE 8000
CMD ["portfolio-mcp"]
