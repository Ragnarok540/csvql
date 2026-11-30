#!/bin/bash
# SQL file query example

# Read files and import data into tables
python3 ../csvql.py --verbose import shops.csv shop
python3 ../csvql.py --verbose import products.csv product

# Print table names
python3 ../csvql.py tables

# Describe tables
python3 ../csvql.py desc shop product

# Query and show results
python3 ../csvql.py --sql-file query_count.sql query ""

# Drop tables
python3 ../csvql.py drop shop product
