# Problem 9.3 - Report Exporters Using ABC and a Factory (Hard)
#
# What we have to do:
#     A reporting service exports the same tabular rows as CSV, JSON, or
#     HTML depending on what the client requests.
#
#     - Define abstract Exporter(ABC) with export(rows) -> str.
#       (Trying to instantiate Exporter directly must fail with TypeError.)
#     - Implement CsvExporter, JsonExporter, and HtmlExporter.
#     - Write factory get_exporter(extension) -> Exporter; raise
#       UnsupportedFormatError for unknown extensions.
#
#     Sample Input :
#         rows = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
#         get_exporter("csv").export(rows)
#         get_exporter("json").export(rows)
#         get_exporter("pdf")
#     Sample Output:
#         id,name
#         1,Asha
#         2,Ravi
#         [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
#         UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
#
# Hint:
#     - Store the mapping {"csv": CsvExporter, "json": JsonExporter, ...}
#       inside get_exporter so adding a format is one dictionary entry.

import json
from abc import ABC, abstractmethod


class UnsupportedFormatError(Exception):
    # Raised when a caller requests an export format we do not support
    pass


class Exporter(ABC):
    @abstractmethod
    def export(self, rows: list[dict[str, object]]) -> str: ...


class CsvExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        if len(rows) == 0:
            return ""
        headers = list(rows[0].keys())
        lines = [",".join(headers)]
        for row in rows:
            values = [str(row[col]) for col in headers]
            lines.append(",".join(values))
        return "\n".join(lines)


class JsonExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        return json.dumps(rows)


class HtmlExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        if len(rows) == 0:
            return "<table></table>"
        headers = list(rows[0].keys())
        header_cells = "".join(f"<th>{h}</th>" for h in headers)
        body_rows: list[str] = []
        for row in rows:
            cells = "".join(f"<td>{row[h]}</td>" for h in headers)
            body_rows.append(f"<tr>{cells}</tr>")
        return f"<table><tr>{header_cells}</tr>{''.join(body_rows)}</table>"


EXPORTERS: dict[str, type[Exporter]] = {
    "csv": CsvExporter,
    "json": JsonExporter,
    "html": HtmlExporter,
}


def get_exporter(extension: str) -> Exporter:
    ext = extension.lower()
    if ext not in EXPORTERS:
        supported = ", ".join(EXPORTERS.keys())
        raise UnsupportedFormatError(
            f"'{extension}' is not supported. Use: {supported}"
        )
    return EXPORTERS[ext]()


# Sample run from the problem statement
if __name__ == "__main__":
    rows: list[dict[str, object]] = [
        {"id": 1, "name": "Asha"},
        {"id": 2, "name": "Ravi"},
    ]
    print(get_exporter("csv").export(rows))
    print(get_exporter("json").export(rows))

    try:
        get_exporter("pdf")
    except UnsupportedFormatError as error:
        print(f"UnsupportedFormatError: {error}")
