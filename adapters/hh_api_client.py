from typing import Any, Dict, List

import requests

from domain.models import Vacancy
from use_cases.parse_vacancies import VacancyProvider


class HeadHunterAPIClient(VacancyProvider):
    """Реализация провайдера данных через официальное API HH.ru."""

    BASE_URL = "https://hh.ru"

    def __init__(self, user_agent: str = "PortfolioParser/1.0"):
        self._headers = {"User-Agent": user_agent}

    def fetch_vacancies(self, query: str, limit: int) -> List[Vacancy]:
        vacancies: List[Vacancy] = []
        page = 0
        per_page = min(limit, 100)

        while len(vacancies) < limit:
            params = {"text": query, "page": page, "per_page": per_page}
            response = requests.get(self.BASE_URL, headers=self._headers, params=params)

            if response.status_code != 200:
                break

            data = response.json()
            items = data.get("items", [])

            if not items:
                break

            for item in items:
                if len(vacancies) >= limit:
                    break
                vacancies.append(self._map_to_entity(item))

            page += 1
            if page >= data.get("pages", 0):
                break

        return vacancies

    def _map_to_entity(self, item: Dict[str, Any]) -> Vacancy:
        """Маппинг JSON-ответа API в доменную модель."""
        salary = item.get("salary") or {}
        return Vacancy(
            id=item.get("id", ""),
            title=item.get("name", ""),
            company=item.get("employer", {}).get("name", "Не указана"),
            salary_from=salary.get("from"),
            salary_to=salary.get("to"),
            currency=salary.get("currency"),
            experience=item.get("experience", {}).get("name", "Не имеет значения"),
            url=item.get("alternate_url", ""),
        )
