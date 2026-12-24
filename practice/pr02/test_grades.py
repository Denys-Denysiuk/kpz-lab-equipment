"""Тести фіксують поведінку модуля grades.

Після виправлення стилю всі тести мають проходити. Тести знаходять функції
і за старими, і за новими (PEP 8) іменами, тож перейменування їх не ламає.
"""

import grades
import pytest


@pytest.mark.parametrize(
    ("rating", "expected"),
    [(50, 5), (45, 5), (44, 4), (38, 4), (37, 3), (30, 3), (29, 2), (0, 2)],
)
def test_grade_boundaries(rating, expected):
    grade = getattr(grades, "grade_for", None) or grades.Grade
    assert grade(rating) == expected


def make_student(name, ratings=None):
    cls = getattr(grades, "Student", None) or grades.student
    return cls(name) if ratings is None else cls(name, ratings)


def test_report_lines():
    students = [make_student("Олена", [48, 46]), make_student("Петро", [35, 41])]
    assert grades.report(students) == (
        "Олена: рейтинг 47, оцінка 5\nПетро: рейтинг 38, оцінка 4"
    )


def test_students_do_not_share_ratings():
    first = make_student("Олена")
    second = make_student("Петро")
    adder = getattr(first, "add_rating", None) or first.add
    adder(50)
    assert second.ratings == []
