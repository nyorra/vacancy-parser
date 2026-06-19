import csv
from typing import List

from domain.models import Vacancy
from use_cases.parse_vacancies import VacancyRepository


class CSVVacancyRepository(VacancyRepository):
    """Реализация репозитория для записи данных в CSV-файл."""

    def __init__(self, file_path: str = "vacancies.csv"):
        self._file_path = file_path

    def save(self, vacancies: List[Vacancy]) -> None:
        fields = [
            "id",
            "title",
            "company",
            "salary_from",
            "salary_to",
            "currency",
            "experience",
            "url",
        ]

        with open(self._file_path, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for vacancy in vacancies:
                writer.writerow(vacancy.__dict__)
