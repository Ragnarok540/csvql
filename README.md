# csvql
`csvql.py` is an easy to use, open source command line tool to
work with CSV files

`csvql.py` has no requirements or dependencies other than Python 3

# Features
- Import one or more CSV files into an SQLite database as tables
- Query and modify the data using SQL
- Export CSV files from the results of SQL queries
- Optionally export data in JSON format

<!-- ## Installation

You can install, upgrade, and uninstall ``csvql.py`` with these commands:

```sh
  $ pip3 install csvql
  $ pip3 install --upgrade csvql
  $ pip3 uninstall csvql
``` -->

## Help

To get help use:

```sh
python3 ./csvql.py -h
```

# Examples

See ``examples`` folder for common and advanced use cases

## Pretty-print query results

Use `query --pretty` to align columns in the terminal. For example, from
the project root with a fresh database:

```sh
python3 ./csvql.py import examples/shops.csv shop
python3 ./csvql.py query --pretty -r 2 "SELECT id, name, city FROM shop ORDER BY id"
```

```text
+----+------------+------------+
| id | name       | city       |
+----+------------+------------+
|  1 | Toys R Us  | Washington |
|  2 | RadioShack | Boston     |
+----+------------+------------+
4 rows in result
2 rows shown
```

Only the displayed rows affect column widths. Use `--all` to show every
row, or put `-H` or `-q` before `query` to hide the header or row counts.
Without `--pretty`, `query` still prints lists.

# Related Projects

- [q](https://github.com/harelba/q)
- [textql](https://github.com/dinedal/textql)
- [csv-sql](https://github.com/alex/csv-sql)
- [qhs](https://github.com/itchyny/qhs)
- [OpenCSV](https://github.com/hyee/OpenCSV)
- [csvkit](https://github.com/wireservice/csvkit)
- [csvfaker](https://github.com/pereorga/csvfaker)
- [vehicle-make-model-data](https://github.com/arthurkao/vehicle-make-model-data)
