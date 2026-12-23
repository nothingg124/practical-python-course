# fileparse.py
#
# Exercise 3.3
import csv


def parse_csv(filename, select=None, types=None, has_headers=True, delimiter=',', silence_errors=True):
    """
    Parse a CSV file into a list of records
    """
    if select and not(has_headers) and not(silence_errors):
        raise RuntimeError("select argument requires column headers")
    with open(filename) as f:
        rows = csv.reader(f, delimiter=delimiter)

        if has_headers:
            headers = next(rows)
        records = []

        if select:
            indices = [headers.index(colname) for colname in select]
            headers = select
        else:
            indices = []

        for row in rows:
            if not row:  # skip empty rows
                continue

            if indices:
                row = [row[index] for index in indices]  # values of columns of indices

            if types:
                try:
                    row = [func(val) for func, val in zip(types, row)]
                except ValueError:
                    if not(silence_errors):
                        print("row cant be converted")

            if has_headers:
                record = dict(zip(headers, row))
            else:
                record = tuple(zip(headers, row))
            records.append(record)

    return records

portfolio = parse_csv('ML/practical-python-course/Work/Data/missing.csv', types=[str, int, float])