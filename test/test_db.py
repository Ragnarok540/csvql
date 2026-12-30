"""Tests for the SQLite helpers used by csvql."""

import unittest
from pathlib import Path
from shutil import rmtree
from tempfile import mkdtemp

from src.db import drop_table, query_db, read_sql, table_sql, tables


class DatabaseTest(unittest.TestCase):
    """Use a fresh database file because each query opens a new connection."""

    def setUp(self):
        self.root = Path(mkdtemp())
        self.addCleanup(rmtree, self.root)
        self.path = str(self.root / "test.db")

    def test_query_db_persists_bound_values(self):
        """A later connection can read committed values by column name."""
        query_db(self.path, "CREATE TABLE shops (id INTEGER, name TEXT)")
        query_db(self.path, "INSERT INTO shops VALUES (?, ?), (?, ?)",
                 (2, "O'Brien", 1, "München"))
        rows = query_db(self.path, "SELECT name FROM shops ORDER BY id")
        self.assertEqual([row["name"] for row in rows], ["München", "O'Brien"])

    def test_query_db_one_returns_first_row(self):
        """Single-row mode respects the ordering of the query."""
        sql = "SELECT 2 AS id UNION ALL SELECT 1 ORDER BY id"
        self.assertEqual(query_db(self.path, sql, one=True)["id"], 1)

    def test_query_db_empty_result(self):
        """No matches yield an empty list or None in single-row mode."""
        sql = "SELECT 1 WHERE 0"
        self.assertEqual(query_db(self.path, sql), [])
        self.assertIsNone(query_db(self.path, sql, one=True))

    def test_read_sql_preserves_utf8_and_newlines(self):
        """SQL files can contain comments and non-ASCII literals."""
        path = self.root / "query.sql"
        sql = "-- café\nSELECT '東京';\n"
        path.write_text(sql, encoding="utf-8")
        self.assertEqual(read_sql(str(path)), sql)

    def test_table_sql_returns_requested_definition(self):
        """The schema lookup must use the table name, not creation order."""
        query_db(self.path, "CREATE TABLE shops (name TEXT)")
        sql = "CREATE TABLE products (id INTEGER, price REAL)"
        query_db(self.path, sql)
        self.assertEqual(table_sql(self.path, "products"), sql)

    def test_tables_excludes_views(self):
        """Only table names appear in the space-separated list."""
        self.assertEqual(tables(self.path), "")
        query_db(self.path, "CREATE TABLE shops (name TEXT)")
        query_db(self.path, "CREATE TABLE products (id INTEGER)")
        query_db(self.path, "CREATE VIEW names AS SELECT name FROM shops")
        names = tables(self.path).split(" ")
        self.assertCountEqual(names, ["shops", "products"])

    def test_drop_table_is_safe_to_repeat(self):
        """Dropping a missing table leaves the remaining tables intact."""
        query_db(self.path, "CREATE TABLE shops (name TEXT)")
        query_db(self.path, "CREATE TABLE products (id INTEGER)")
        drop_table(self.path, "shops")
        drop_table(self.path, "shops")
        self.assertEqual(tables(self.path), "products")
