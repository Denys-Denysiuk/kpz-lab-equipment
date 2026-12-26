"""Рахунки навчальної майстерні з ремонту ноутбуків."""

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


class Order:
    """Замовлення на ремонт."""

    def __init__(self, client, phone, email, kind, hours, parts, urgent, days):
        self.client = client
        self.phone = phone
        self.email = email
        self.kind = kind
        self.hours = hours
        self.parts = parts
        self.urgent = urgent
        self.days = days


def work_cost(order):
    """Рахує вартість роботи."""
    if order.kind == ServiceKind.REPAIR:
        return order.hours * REPAIR_HOURLY_RATE
    return FIXED_SERVICE_PRICES[order.kind]


def parts_cost(order):
    """Рахує вартість деталей з урахуванням знижки."""
    cost = sum(p[1] for p in order.parts)
    if cost > PARTS_DISCOUNT_THRESHOLD:
        cost -= cost * PARTS_DISCOUNT_RATE
    return cost


def storage_cost(order):
    """Рахує плату за зберігання понад безплатний строк."""
    if order.days > FREE_STORAGE_DAYS:
        return (order.days - FREE_STORAGE_DAYS) * STORAGE_DAILY_RATE
    return 0


def order_total(order):
    """Рахує повну вартість замовлення."""
    subtotal = work_cost(order) + parts_cost(order)
    if order.urgent:
        subtotal += subtotal * URGENT_MARKUP_RATE
    return subtotal + storage_cost(order)


def invoice(order, mode):
    """Формує рахунок: mode = 1 - текст для клієнта, 2 - рядок журналу."""
    total = order_total(order)
    if mode == 1:
        text = "Клієнт: " + order.client + ", тел. " + order.phone + "\n"
        for p in order.parts:
            text = text + "  " + p[0] + ": " + f"{p[1]:.2f}" + " грн\n"
        text = text + "До сплати: " + f"{total:.2f}" + " грн"
        return text
    else:
        return order.client + ";" + str(order.kind) + ";" + f"{total:.2f}"


def monthly_total(orders):
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order_total(order) for order in orders), 2)
