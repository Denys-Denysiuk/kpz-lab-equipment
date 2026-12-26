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


def order_total(order):
    """Рахує повну вартість замовлення."""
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
    return x


def invoice(order, mode):
    """Формує рахунок: mode = 1 - текст для клієнта, 2 - рядок журналу."""
    x = order_total(order)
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
    return round(sum(order_total(order) for order in orders), 2)
