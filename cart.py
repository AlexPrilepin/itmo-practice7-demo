def total(items):
    return sum(item["price"] * item["count"] for item in items)


def line_count(items):
    return len(items)


def display_total(items):
    return f"{total(items)} RUB"


def average(items):
    if not items:
        return 0
    return total(items) / line_count(items)
