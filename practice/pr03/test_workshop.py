"""Характеризаційні тести: фіксують поведінку workshop до рефакторингу.

Очікувані значення змінювати не можна. Якщо рефакторинг змінює спосіб
створення замовлення чи назви функцій, оновіть лише три адаптери нижче.
"""

import pytest
import workshop

SSD = ("SSD 1 ТБ", 2400.0)
SCREEN = ("Матриця 15.6", 3600.0)


# --- адаптери: єдине місце, що залежить від інтерфейсу модуля ---


def make_order(kind=2, hours=2, parts=(), urgent=False, days=0):
    return workshop.Order(
        client=workshop.Client("Олена Коваль", "+380501112233", "olena@example.com"),
        kind=workshop.ServiceKind(kind),
        hours=hours,
        parts=[workshop.Part(name, price) for name, price in parts],
        is_urgent=urgent,
        storage_days=days,
    )


def client_text(order):
    return workshop.client_invoice(order)


def journal_line(order):
    return workshop.journal_line(order)


# --- тести: очікувані значення не змінюються ---


@pytest.mark.parametrize(
    ("params", "expected"),
    [
        ({"kind": 1}, "200.00"),
        ({"kind": 2, "hours": 3}, "1050.00"),
        ({"kind": 3}, "300.00"),
        ({"kind": 2, "parts": [SSD]}, "3100.00"),
        ({"kind": 1, "parts": [("Плата", 5000.0)]}, "5200.00"),
        ({"kind": 2, "parts": [SSD, SCREEN]}, "6400.00"),
        ({"kind": 3, "urgent": True}, "375.00"),
        ({"kind": 1, "days": 7}, "200.00"),
        ({"kind": 1, "days": 10}, "260.00"),
        ({"kind": 1, "urgent": True, "days": 8}, "270.00"),
    ],
)
def test_journal_line(params, expected):
    order = make_order(**params)
    kind = params["kind"]
    assert journal_line(order) == f"Олена Коваль;{kind};{expected}"


def test_client_text():
    order = make_order(kind=2, hours=2, parts=[SSD])
    assert client_text(order) == (
        "Клієнт: Олена Коваль, тел. +380501112233\n"
        "  SSD 1 ТБ: 2400.00 грн\n"
        "До сплати: 3100.00 грн"
    )


def test_monthly_total():
    orders = [
        make_order(kind=1),
        make_order(kind=2, parts=[SSD, SCREEN]),
        make_order(kind=3, urgent=True, days=10),
    ]
    assert workshop.monthly_total(orders) == 7035.0


def test_monthly_total_without_orders():
    assert workshop.monthly_total([]) == 0


def test_unknown_kind_is_rejected():
    client = workshop.Client("Іван", "", "")
    with pytest.raises(ValueError):
        workshop.Order(client=client, kind=9)
