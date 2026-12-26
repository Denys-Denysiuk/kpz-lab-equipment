"""Рахунки навчальної майстерні з ремонту ноутбуків."""

from dataclasses import dataclass, field
from enum import IntEnum


class ServiceKind(IntEnum):
    """Вид послуги майстерні."""

    DIAGNOSTICS = 1
    REPAIR = 2
    CLEANING = 3


DIAGNOSTICS_PRICE = 200
REPAIR_HOURLY_RATE = 350
CLEANING_PRICE = 300

FIXED_SERVICE_PRICES = {
    ServiceKind.DIAGNOSTICS: DIAGNOSTICS_PRICE,
    ServiceKind.CLEANING: CLEANING_PRICE,
}

PARTS_DISCOUNT_THRESHOLD = 5000
PARTS_DISCOUNT_RATE = 0.05

URGENT_MARKUP_RATE = 0.25

FREE_STORAGE_DAYS = 7
STORAGE_DAILY_RATE = 20


@dataclass
class Client:
    """Дані клієнта."""

    name: str
    phone: str
    email: str


@dataclass
class Part:
    """Деталь для ремонту."""

    name: str
    price: float


@dataclass
class Order:
    """Замовлення на ремонт."""

    client: Client
    kind: ServiceKind
    hours: int = 0
    parts: list[Part] = field(default_factory=list)
    is_urgent: bool = False
    storage_days: int = 0

    def __post_init__(self) -> None:
        """Відхиляє невідомий вид послуги винятком ValueError."""
        self.kind = ServiceKind(self.kind)

    def work_cost(self) -> float:
        """Рахує вартість роботи."""
        if self.kind == ServiceKind.REPAIR:
            return self.hours * REPAIR_HOURLY_RATE
        return FIXED_SERVICE_PRICES[self.kind]

    def parts_cost(self) -> float:
        """Рахує вартість деталей з урахуванням знижки."""
        cost = sum(part.price for part in self.parts)
        if cost > PARTS_DISCOUNT_THRESHOLD:
            cost -= cost * PARTS_DISCOUNT_RATE
        return cost

    def storage_cost(self) -> float:
        """Рахує плату за зберігання понад безплатний строк."""
        if self.storage_days > FREE_STORAGE_DAYS:
            return (self.storage_days - FREE_STORAGE_DAYS) * STORAGE_DAILY_RATE
        return 0

    def total(self) -> float:
        """Рахує повну вартість замовлення."""
        subtotal = self.work_cost() + self.parts_cost()
        if self.is_urgent:
            subtotal += subtotal * URGENT_MARKUP_RATE
        return subtotal + self.storage_cost()


def client_invoice(order: Order) -> str:
    """Формує текстовий рахунок для клієнта."""
    lines = [f"Клієнт: {order.client.name}, тел. {order.client.phone}"]
    lines.extend(f"  {part.name}: {part.price:.2f} грн" for part in order.parts)
    lines.append(f"До сплати: {order.total():.2f} грн")
    return "\n".join(lines)


def journal_line(order: Order) -> str:
    """Формує рядок журналу для замовлення."""
    return f"{order.client.name};{int(order.kind)};{order.total():.2f}"


def monthly_total(orders: list[Order]) -> float:
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order.total() for order in orders), 2)
