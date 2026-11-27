"""Version 1 portfolio schema. All configured fields must be public."""
from datetime import date
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl, model_validator

Text = Annotated[str, Field(min_length=1, strict=True)]
Month = Annotated[str, Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$", strict=True)]
SkillCategory = Literal["programming_languages", "frameworks", "developer_tools", "domains"]

class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

class Profile(Model):
    name: Text
    headline: Text
    summary: Text
    location: Text | None = None
    website: HttpUrl | None = None
    github: HttpUrl | None = None
    linkedin: HttpUrl | None = None

class DateRange(Model):
    start_date: Month
    end_date: Month | None = None

    @model_validator(mode="after")
    def ordered_dates(self):
        if self.end_date and self.end_date < self.start_date:
            raise ValueError("end_date must not precede start_date")
        return self

class Education(DateRange):
    institution: Text
    degree: Text
    field_of_study: Text
    minors: list[Text] = Field(default_factory=list)
    status: Literal["in_progress", "completed", "incomplete"]

class Experience(DateRange):
    organization: Text
    title: Text
    employment_type: Text
    description: Text
    achievements: list[Text] = Field(default_factory=list)
    technologies: list[Text] = Field(default_factory=list)

class Skills(Model):
    programming_languages: list[Text] = Field(default_factory=list)
    frameworks: list[Text] = Field(default_factory=list)
    developer_tools: list[Text] = Field(default_factory=list)
    domains: list[Text] = Field(default_factory=list)

class Project(Model):
    id: Annotated[str, Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")]
    name: Text
    description: Text
    status: Literal["planned", "in_progress", "completed", "archived"]
    technologies: list[Text] = Field(default_factory=list)
    highlights: list[Text] = Field(default_factory=list)
    repository_url: HttpUrl | None = None
    demo_url: HttpUrl | None = None

class Certification(Model):
    name: Text
    issuer: Text
    issue_date: Month
    credential_url: HttpUrl | None = None

class Resume(Model):
    url: HttpUrl | None = None
    text: Text | None = None
    last_updated: date

    @model_validator(mode="after")
    def has_content(self):
        if not (self.url or self.text):
            raise ValueError("resume requires a public URL or text")
        return self

class Contact(Model):
    email: EmailStr | None = None
    website: HttpUrl | None = None
    github: HttpUrl | None = None
    linkedin: HttpUrl | None = None

class PortfolioData(Model):
    schema_version: Literal["1.0"]
    last_updated: date
    profile: Profile
    education: list[Education]
    experience: list[Experience]
    skills: Skills
    projects: list[Project]
    certifications: list[Certification]
    resume: Resume
    contact: Contact

    @model_validator(mode="after")
    def unique_projects(self):
        ids = [project.id for project in self.projects]
        if len(ids) != len(set(ids)):
            raise ValueError("project identifiers must be unique")
        return self
