from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Vacancy:
    """Чистая сущность вакансии, независимая от внешних API."""

    id: str
    title: str
    company: str
    salary_from: Optional[int]
    salary_to: Optional[int]
    currency: Optional[str]
    experience: str
    url: str
