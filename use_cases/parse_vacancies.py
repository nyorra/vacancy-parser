from abc import ABC, abstractmethod
from typing import List

from domain.models import Vacancy


class VacancyProvider(ABC):
    """Абстрактный источник данных о вакансиях."""

    @abstractmethod
    def fetch_vacancies(self, query: str, limit: int) -> List[Vacancy]:
        pass


class VacancyRepository(ABC):
    """Абстрактное хранилище для сохранения данных."""

    @abstractmethod
    def save(self, vacancies: List[Vacancy]) -> None:
        pass


class ParseVacanciesUseCase:
    """Сценарий использования: сбор и сохранение вакансий."""

    def __init__(self, provider: VacancyProvider, repository: VacancyRepository):
        self._provider = provider
        self._repository = repository

    def execute(self, query: str, limit: int) -> None:
        print(f"Запуск парсинга по запросу: '{query}'...")
        vacancies = self._provider.fetch_vacancies(query, limit)

        if not vacancies:
            print("Вакансии не найдены.")
            return

        self._repository.save(vacancies)
        print(f"Успешно сохранено {len(vacancies)} вакансий.")
