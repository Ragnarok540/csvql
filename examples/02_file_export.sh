#!/bin/bash
# CSV file exporting example

# Read file and import data into table
python3 ../csvql.py --verbose import shops.csv shop

# Query table and write file
python3 ../csvql.py --verbose export shops2.csv "select * from shop where id in (1, 2)"

# Drop table
python3 ../csvql.py drop shop
