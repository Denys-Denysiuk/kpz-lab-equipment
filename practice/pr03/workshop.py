"""Рахунки навчальної майстерні з ремонту ноутбуків."""


class Order:
    """Замовлення на ремонт."""

    def __init__(self, client, phone, email, kind, hours, parts, urgent, days):
        self.client = client
        self.phone = phone
        self.email = email
        self.kind = kind  # 1 - діагностика, 2 - ремонт, 3 - чищення
        self.hours = hours
        self.parts = parts  # список пар (назва, ціна)
        self.urgent = urgent
        self.days = days  # скільки днів готове замовлення чекає на видачу


def invoice(order, mode):
    """Формує рахунок: mode = 1 - текст для клієнта, 2 - рядок журналу."""
    # рахуємо роботу
    if order.kind == 1:
        x = 200
    elif order.kind == 2:
        x = order.hours * 350
    elif order.kind == 3:
        x = 300
    # рахуємо деталі
    y = 0
    for p in order.parts:
        y = y + p[1]
    # знижка на деталі
    if y > 5000:
        y = y - y * 0.05
    # терміновість
    x = x + y
    if order.urgent:
        x = x + x * 0.25
    # зберігання
    if order.days > 7:
        x = x + (order.days - 7) * 20
    # x = x + x * 0.2  # ПДВ, поки не потрібно
    if mode == 1:
        text = "Клієнт: " + order.client + ", тел. " + order.phone + "\n"
        for p in order.parts:
            text = text + "  " + p[0] + ": " + f"{p[1]:.2f}" + " грн\n"
        text = text + "До сплати: " + f"{x:.2f}" + " грн"
        return text
    else:
        return order.client + ";" + str(order.kind) + ";" + f"{x:.2f}"


def monthly_total(orders):
    """Рахує загальну суму за всіма замовленнями місяця."""
    total = 0
    for order in orders:
        if order.kind == 1:
            x = 200
        elif order.kind == 2:
            x = order.hours * 350
        elif order.kind == 3:
            x = 300
        y = 0
        for p in order.parts:
            y = y + p[1]
        if y > 5000:
            y = y - y * 0.05
        x = x + y
        if order.urgent:
            x = x + x * 0.25
        if order.days > 7:
            x = x + (order.days - 7) * 20
        total = total + x
    return round(total, 2)


def old_discount(order):
    """Стара знижка постійним клієнтам."""
    if order.client in ["Іван", "Олена"]:
        return 0.1
    return 0
