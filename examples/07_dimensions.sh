#!/bin/bash
# Load dimensions

python3 ../csvql.py import shops.csv shop
python3 ../csvql.py import products.csv product
python3 ../csvql.py import customers.csv customer

python3 ../csvql.py tables
