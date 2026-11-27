import pytest
from pydantic import ValidationError
from portfolio_mcp.models import PortfolioData

def test_valid(data):
    assert PortfolioData.model_validate(data).profile.name == 'Alex Example'

@pytest.mark.parametrize('change', ['required', 'url', 'month', 'day', 'duplicate', 'dates', 'resume', 'extra'])
def test_invalid(data, change):
    if change == 'required': del data['profile']['name']
    if change == 'url': data['profile']['website'] = 'file:///secret'
    if change == 'month': data['education'][0]['start_date'] = '2026-13'
    if change == 'day': data['last_updated'] = '2026-02-30'
    if change == 'duplicate': data['projects'] *= 2
    if change == 'dates': data['experience'][0]['end_date'] = '2020-01'
    if change == 'resume': data['resume'].update(url=None, text=None)
    if change == 'extra': data['contact']['secret'] = 'not permitted'
    with pytest.raises(ValidationError): PortfolioData.model_validate(data)

def test_optional_empty(data):
    for key in ['education', 'experience', 'projects', 'certifications']: data[key] = []
    data['contact'] = {}
    data['resume']['text'] = None
    assert PortfolioData.model_validate(data).contact.email is None
