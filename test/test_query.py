"""Exercise query output through the command line and a real SQLite database."""

import subprocess
import sys
import unittest
from pathlib import Path


CLI = Path(__file__).resolve().parents[1] / "csvql.py"


def query(sql, *options, flags=()):
    """Run a standalone query without creating a database file."""
    return subprocess.check_output(
        [sys.executable, "-X", "utf8", str(CLI), "-c", ":memory:",
         *flags, "query", sql, *options],
        encoding="utf-8",
    )


class QueryTest(unittest.TestCase):
    """Check table layout and the existing output options together."""

    def test_pretty_uses_only_visible_rows(self):
        """A hidden row must not widen the columns."""
        sql = ("SELECT 'Pear' AS name, 2.5 AS price UNION ALL "
               "SELECT 'Fig', NULL UNION ALL SELECT 'Pineapple', 123456")
        self.assertEqual(query(sql, "--pretty", "-r", "2"),
                         "+------+-------+\n"
                         "| name | price |\n"
                         "+------+-------+\n"
                         "| Pear |   2.5 |\n"
                         "| Fig  | NULL  |\n"
                         "+------+-------+\n"
                         "3 rows in result\n"
                         "2 rows shown\n")

    def test_pretty_quiet_without_header(self):
        """Keep wide and combining characters aligned and line breaks visible."""
        sql = ("SELECT '北京' AS location, 'a' || char(10) || 'b' AS notes "
               "UNION ALL SELECT 'e\u0301', ''")
        self.assertEqual(query(sql, "--pretty", "--all", flags=("-H", "-q")),
                         "+------+------+\n"
                         "| 北京 | a\\nb |\n"
                         "| e\u0301    |      |\n"
                         "+------+------+\n")

    def test_empty_result(self):
        """An empty result has no first row to read column names from."""
        for options in [(), ("--pretty",)]:
            self.assertEqual(query("SELECT 1 WHERE 0", *options),
                             "0 rows in result\n")

    def test_zero_limit(self):
        """Do not print a row when the summary says none are shown."""
        self.assertEqual(query("SELECT 1", "--pretty", "-r", "0"),
                         "1 rows in result\n0 rows shown\n")

    def test_default_format(self):
        """Existing commands still print Python lists."""
        self.assertEqual(query("SELECT 1 AS id, 'Fig' AS name"),
                         "['id', 'name']\n[1, 'Fig']\n1 rows in result\n")
