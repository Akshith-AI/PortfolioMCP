import json
from pathlib import Path
import pytest
from portfolio_mcp.repository import PortfolioRepository

ROOT = Path(__file__).resolve().parents[1]

@pytest.fixture
def data():
    return json.loads((ROOT / 'data/portfolio.example.json').read_text())

@pytest.fixture
def repo():
    return PortfolioRepository(ROOT / 'data/portfolio.example.json')
