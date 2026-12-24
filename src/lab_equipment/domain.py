"""Модель предметної області: обладнання та його видача студентам."""

from dataclasses import dataclass
from datetime import date, timedelta

MAX_LOAN_DAYS = 14


@dataclass
class Equipment:
    """Одиниця лабораторного обладнання."""

    inventory_no: str
    name: str
    id: int | None = None


@dataclass
class Loan:
    """Видача обладнання студентові."""

    equipment_id: int
    student_name: str
    issued_on: date
    due_on: date
    returned_on: date | None = None
    id: int | None = None

    @property
    def is_active(self) -> bool:
        """Чи обладнання ще не повернуто."""
        return self.returned_on is None


def is_valid_loan_period(issued_on: date, due_on: date) -> bool:
    """Перевіряє, що строк видачі триває від 0 до MAX_LOAN_DAYS днів.

    Args:
        issued_on: Дата видачі.
        due_on: Запланована дата повернення.

    Returns:
        True, якщо дата повернення не раніша за дату видачі
        і не пізніша за MAX_LOAN_DAYS днів після неї.
    """
    return issued_on <= due_on <= issued_on + timedelta(days=MAX_LOAN_DAYS)


def can_issue(loans: list[Loan]) -> bool:
    """Перевіряє, чи можна видати обладнання з такою історією видач.

    Args:
        loans: Усі видачі цієї одиниці обладнання.

    Returns:
        True, якщо серед видач немає активної (неповерненої).
    """
    return not any(loan.is_active for loan in loans)
