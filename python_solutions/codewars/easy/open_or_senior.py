def open_or_senior(data: list) -> list:
    return ["Senior" if (i[0] >= 55 and i[1] > 7) else "Open" for i in data]