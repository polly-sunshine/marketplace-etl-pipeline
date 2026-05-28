# Marketplace ETL Pipeline

Simple ETL pipeline project built with Python and pandas.

## Project Overview

This project demonstrates a basic ETL (Extract, Transform, Load) workflow using marketplace e-commerce datasets.

The pipeline loads raw CSV datasets, performs cleaning and transformations, calculates business metrics, and exports processed datasets.

## Tools Used

- Python
- pandas
- VS Code

## Dataset

Brazilian E-Commerce Public Dataset by Olist

Source:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## ETL Workflow

### Extract

- Load raw CSV datasets using pandas

### Transform

- Convert date columns to datetime format
- Remove rows with missing delivery dates
- Merge datasets
- Calculate delivery duration
- Generate monthly revenue metrics

### Load

- Export processed datasets to CSV files

## Output Files

The pipeline generates:

- clean_orders.csv
- monthly_revenue.csv

## Key Concepts Used

- Data cleaning
- Missing value handling
- Dataset merging
- Date transformations
- Aggregations
- CSV export

## Project Goal

The goal of this project is to practice building simple ETL workflows and gain hands-on experience with data processing using Python and pandas.