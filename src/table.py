import sys
import unicodedata


def type_value(value) -> str:
    if value == "":
        return "NULL"
    try:
        int(value)
        return "INTEGER"
    except ValueError:
        try:
            float(value)
            return "REAL"
        except ValueError:
            return "TEXT"


def type_column(table: list, column: int) -> str:
    integer = False
    real = False
    text = False
    for row in table:
        type_c = type_value(row[column])
        if type_c == "INTEGER":
            integer = True
        elif type_c == "REAL":
            real = True
        elif type_c == "TEXT":
            text = True
    if text:
        return "TEXT"
    if real:
        return "REAL"
    if integer:
        return "INTEGER"
    return "TEXT"


def types(table: list, header: bool = True) -> list[str]:
    if header:
        table.pop(0)
    typs = []
    for column in range(0, len(table[0])):
        typs.append(type_column(table, column))
    return typs


def columns(table: list, header: bool = True):
    cols = []
    table_header = table[0]
    counter = 0
    for column in table_header:
        if header:
            cols.append(column)
        else:
            cols.append(f"col_{counter}")
            counter = counter + 1
    return cols


def create_table(name: str, table: list, header: bool = True):
    statement = []
    statement.append("CREATE TABLE")
    statement.append(name)
    statement.append("(")
    cols = columns(table, header)
    typs = types(table, header)
    col_types = list(zip(cols, typs))
    col_types = list(map(lambda x: " ".join(list(x)), col_types))
    statement.append(", ".join(col_types))
    statement.append(");")
    return " ".join(statement)


def bulk_insert(name: str, table: list, header: bool = True):
    if not header:
        table.pop(0)
    statement = []
    statement.append("INSERT INTO")
    statement.append(name)
    statement.append("VALUES")
    counter = 0
    for row in table:
        statement.append("(")
        for column in range(0, len(table[0])):
            type_c = type_value(row[column])
            if type_c == "NULL":
                statement.append("NULL")
            else:
                statement.append(f"'{row[column]}'")
            if column < (len(table[0]) - 1):
                statement.append(",")
        statement.append(")")
        if counter < (len(table) - 1):
            statement.append(",")
        counter = counter + 1
    statement.append(";")
    return " ".join(statement)


def _cell(value):
    """Escape control characters so each result occupies one terminal line."""
    text = "NULL" if value is None else str(value)
    if text.isprintable():
        return text
    return "".join(c if c.isprintable() else repr(c)[1:-1] for c in text)


def _width(text):
    """Count terminal columns, allowing for wide characters and accents."""
    if text.isascii():
        return len(text)
    return sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1
               for c in text if not unicodedata.combining(c))


def _pretty_row(row, widths):
    """Right-align numbers and left-align other values."""
    cells = []
    for value, width in zip(row, widths):
        text = _cell(value)
        pad = " " * (width - _width(text))
        cells.append(pad + text if isinstance(value, (int, float)) else text + pad)
    return "| " + " | ".join(cells) + " |"


def _print_pretty(rows, header):
    """Size columns from the visible rows and optional headings."""
    if header:
        widths = [_width(_cell(key)) for key in rows[0].keys()]
    else:
        widths = [0] * len(rows[0])
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], _width(_cell(value)))

    border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"
    print(border)
    if header:
        print(_pretty_row(rows[0].keys(), widths))
        print(border)
    for row in rows:
        print(_pretty_row(row, widths))
    print(border)


def print_table(table: list, header: bool = True, maxr: int = sys.maxsize,
                pretty: bool = False):
    """Print at most maxr rows in the requested format."""
    if not table or maxr <= 0:
        return
    rows = table[:maxr] if maxr < len(table) else table
    if pretty:
        _print_pretty(rows, header)
        return
    if header:
        print(rows[0].keys())
    for row in rows:
        print(list(row))
