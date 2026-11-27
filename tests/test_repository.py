import pytest
from portfolio_mcp.models import PortfolioData
from portfolio_mcp.repository import ConfigurationError, PortfolioRepository

def test_sections(repo, data):
    data = PortfolioData.model_validate(data).model_dump(mode='json')
    for name in ['education', 'experience', 'skills', 'projects', 'certifications', 'resume', 'contact']:
        assert getattr(repo, 'get_' + name)() == data[name]
    assert repo.get_profile()['last_updated'] == data['last_updated']

def test_filter(repo):
    assert repo.get_skills('frameworks') == {'frameworks': ['PyTorch', 'FastAPI']}
    with pytest.raises(ValueError): repo.get_skills('unknown')
    assert len(repo.get_projects(technology='pYtHoN')) == 1
    assert len(repo.get_projects(project_id='example-project', technology='Python')) == 1
    assert repo.get_projects(project_id='example-project', technology='Rust') == []
    assert repo.get_projects(project_id='missing') == []
    with pytest.raises(ValueError): repo.get_projects(technology=' ')

def test_detached(repo):
    repo.get_projects()[0]['technologies'].clear()
    assert repo.get_projects()[0]['technologies']

@pytest.mark.parametrize('content', [None, '{', '{}'])
def test_bad_file(tmp_path, content):
    path = tmp_path / 'private.json'
    if content is not None: path.write_text(content)
    with pytest.raises(ConfigurationError) as exc: PortfolioRepository(path)
    assert str(path) not in str(exc.value)

def test_non_utf8(tmp_path):
    path = tmp_path / 'bad.json'
    path.write_bytes(b'\xff')
    with pytest.raises(ConfigurationError): PortfolioRepository(path)
