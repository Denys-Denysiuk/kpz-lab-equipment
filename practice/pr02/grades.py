"""Обчислення підсумкових оцінок студентів за 50-бальною шкалою."""


def grade_for(rating: int) -> int:
    """Переводить рейтинг за 50-бальною шкалою в оцінку за п'ятибальною.

    Args:
        rating: Рейтинг від 0 до 50.

    Returns:
        Оцінка 5, 4, 3 або 2.
    """
    if rating >= 45:
        return 5
    if rating >= 38:
        return 4
    if rating >= 30:
        return 3
    return 2


def average_rating(ratings: list[float]) -> float:
    """Обчислює середній рейтинг зі списку оцінок.

    Args:
        ratings: Непорожній список рейтингів студента.

    Returns:
        Середнє арифметичне рейтингів.
    """
    return sum(ratings) / len(ratings)


class Student:
    """Студент та його історія рейтингів."""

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
        """Повертає округлений середній рейтинг і відповідну оцінку.

        Returns:
            Кортеж (середній рейтинг, оцінка за 5-бальною шкалою).
        """
        avg = round(average_rating(self.ratings))
        return (avg, grade_for(avg))


def report(students: list[Student]) -> str:
    """Формує текстовий звіт з підсумками для списку студентів.

    Args:
        students: Список об'єктів Student.

    Returns:
        Багаторядковий рядок зі звітом.
    """
    lines = []
    for student in students:
        avg, grade = student.result()
        lines.append(f"{student.name}: рейтинг {avg}, оцінка {grade}")
    return "\n".join(lines)
