# Q3. Compute descriptive statistics and group summaries (totals by store, average basket).

import pandas as pd
import sys

# writing output into txt file
sys.stdout = open('./Outputs/Q3_output.txt', 'w')


# Reading DataSet or Extracting 
data_csv=pd.read_csv('./Datasets/sample.csv')
print(data_csv)


# Descriptive Statistics

# Summary of DataSet
print(data_csv.describe())

# Total Sales per store

total_sales=data_csv.groupby('store_id')['total'].sum()
print(total_sales)


# Average sales 
avg_sales=data_csv.groupby('store_id')['total'].sum()/data_csv.groupby('store_id')['store_id'].count()
print(avg_sales)
