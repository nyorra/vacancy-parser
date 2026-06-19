from adapters.csv_repository import CSVVacancyRepository
from adapters.hh_api_client import HeadHunterAPIClient
from use_cases.parse_vacancies import ParseVacanciesUseCase


def main():
    # Инициализируем инфраструктуру
    api_client = HeadHunterAPIClient()
    csv_repo = CSVVacancyRepository(file_path="python_vacancies.csv")

    # Внедряем зависимости в бизнес-логику (Use Case)
    parser = ParseVacanciesUseCase(provider=api_client, repository=csv_repo)

    # Выполняем сценарий
    search_query = "Python developer"
    max_vacancies = 150

    parser.execute(query=search_query, limit=max_vacancies)


if __name__ == "__main__":
    main()
