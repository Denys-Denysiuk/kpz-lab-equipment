"""Модуль для обчислення підсумкових оцінок студентів."""


def grade_for(rating: int) -> int:
    """Повертає оцінку за 5-бальною шкалою відповідно до рейтингу.

    Args:
        rating: Рейтинг студента за 50-бальною шкалою.

    Returns:
        Цілочисельна оцінка (5, 4, 3 або 2).
    """
    if rating >= 45:
        return 5
    if rating >= 38:
        return 4
    if rating >= 30:
        return 3
    return 2


def average_rating(ratings: list[float]) -> float:
    """Обчислює середній рейтинг студента.

    Args:
        ratings: Непорожній список числових рейтингів.

    Returns:
        Середнє арифметичне значення.
    """
    return sum(ratings) / len(ratings)


class Student:
    """Клас для представлення студента та його рейтингів."""

    def __init__(self, name: str, ratings: list[float] | None = None) -> None:
        self.name = name
        self.ratings: list[float] = [] if ratings is None else ratings

    def add_rating(self, rating: float) -> None:
        """Додає новий рейтинг студентові.

        Args:
            rating: Значення рейтингу.
        """
        self.ratings.append(rating)

    def result(self) -> tuple[int, int]:
        """Повертає округлений середній рейтинг та підсумкову оцінку.

        Returns:
            Кортеж у форматі (середній рейтинг, оцінка).
        """
        avg = round(average_rating(self.ratings))
        return avg, grade_for(avg)


def report(students: list[Student]) -> str:
    """Формує текстовий звіт з підсумками успішності.

    Args:
        students: Список об'єктів Student.

    Returns:
        Багаторядковий текстовий звіт.
    """
    return "\n".join(
        f"{student.name}: рейтинг {avg}, оцінка {grade}"
        for student in students
        for avg, grade in [student.result()]
    )
    