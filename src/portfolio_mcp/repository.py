"""Load once at startup; return detached JSON-compatible values."""
from pathlib import Path
from pydantic import ValidationError
from .models import PortfolioData, SkillCategory, Skills

class ConfigurationError(ValueError):
    """Safe startup error without configuration content or local paths."""

class PortfolioRepository:
    def __init__(self, path: str | Path):
        try:
            content = Path(path).read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            raise ConfigurationError("Cannot read portfolio data; check PORTFOLIO_DATA_PATH and permissions.") from None
        try:
            self._data = PortfolioData.model_validate_json(content)
        except (ValidationError, ValueError):
            raise ConfigurationError("Invalid portfolio JSON or schema; validate against the documented schema.") from None

    def _section(self, name: str):
        return self._data.model_dump(mode="json")[name]

    def get_profile(self) -> dict:
        return {**self._section("profile"), "last_updated": self._data.last_updated.isoformat()}

    def get_education(self) -> list[dict]:
        return self._section("education")

    def get_experience(self) -> list[dict]:
        return self._section("experience")

    def get_skills(self, category: SkillCategory | None = None) -> dict:
        if category is not None and category not in Skills.model_fields:
            raise ValueError("Unsupported skill category")
        skills = self._section("skills")
        return skills if category is None else {category: skills[category]}

    def get_projects(self, project_id: str | None = None, technology: str | None = None) -> list[dict]:
        for value in (project_id, technology):
            if value is not None and (not isinstance(value, str) or not value.strip() or len(value) > 200):
                raise ValueError("Project filters must contain 1–200 characters")
        return [p for p in self._section("projects")
                if (project_id is None or p["id"] == project_id.strip())
                and (technology is None or technology.strip().casefold() in
                     [t.casefold() for t in p["technologies"]])]

    def get_certifications(self) -> list[dict]:
        return self._section("certifications")

    def get_resume(self) -> dict:
        return self._section("resume")

    def get_contact(self) -> dict:
        return self._section("contact")
