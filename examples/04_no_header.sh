#!/bin/bash
# CSV file with no header example

# Read file and import data into table
python3 ../csvql.py --verbose --header import shops_nh.csv shop

# Describe tables
python3 ../csvql.py desc shop

# Query and show results
python3 ../csvql.py --verbose query "select * from shop"

# Drop tables
python3 ../csvql.py drop shop
