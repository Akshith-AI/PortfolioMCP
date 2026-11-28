"""Exercise CLI .env behavior from an unrelated working directory."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def run(tmp_path, *args, overrides=None):
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(('MCP_', 'PORTFOLIO_', 'LOG_LEVEL', 'PYTHON_DOTENV_DISABLED'))}
    env.update(overrides or {})
    return subprocess.run([sys.executable, '-m', 'portfolio_mcp', '--validate', *args],
                          cwd=tmp_path, env=env, capture_output=True, timeout=15)

def test_loads_current_directory_env(tmp_path):
    (tmp_path / '.env').write_text(f'PORTFOLIO_DATA_PATH="{ROOT / "data/portfolio.example.json"}"\n')
    assert run(tmp_path).returncode == 0

def test_shell_takes_precedence(tmp_path):
    (tmp_path / '.env').write_text('PORTFOLIO_DATA_PATH=does-not-exist.json\n')
    assert run(tmp_path, overrides={'PORTFOLIO_DATA_PATH': str(ROOT / 'data/portfolio.example.json')}).returncode == 0

def test_explicit_env_file(tmp_path):
    (tmp_path / '.env').write_text('PORTFOLIO_DATA_PATH=does-not-exist.json\n')
    custom = tmp_path / 'custom.env'
    custom.write_text(f'PORTFOLIO_DATA_PATH="{ROOT / "data/portfolio.example.json"}"\n')
    assert run(tmp_path, '--env-file', str(custom)).returncode == 0

def test_missing_explicit_file_fails(tmp_path):
    result = run(tmp_path, '--env-file', 'missing.env')
    assert result.returncode == 2
    assert b'Specified environment file' in result.stderr
    assert b'Traceback' not in result.stderr
