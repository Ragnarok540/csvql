#!/bin/bash
# CSV file importing example

# Read file and import data into table
python3 ../csvql.py --verbose import shops.csv shop

# Describe table
python3 ../csvql.py desc shop

# Query table and show results
python3 ../csvql.py --verbose query "select * from shop"

# Drop table
python3 ../csvql.py drop shop
