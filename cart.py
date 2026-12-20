def total(items):
    return sum(item["price"] for item in items)


def line_count(items):
    return len(items)


def display_total(items):
    return f"{total(items)} RUB"


def average(items):
    return total(items) / line_count(items)
