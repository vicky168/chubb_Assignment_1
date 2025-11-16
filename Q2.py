# Q2.Filter and subset rows/columns (e.g., sales for a store, date ranges, high-value
#  transactions).
import pandas as pd
import sys

# writing output into txt file
sys.stdout = open('./Outputs/Q2_output.txt', 'w')


# Reading DataSet or Extracting 
data_csv=pd.read_csv('./Datasets/sample.csv')
print(data_csv)


# Filtering 

# Filtering rows based on specific row factor
filter_row=data_csv[data_csv['store_name']=='Downtown']
print(filter_row)

# Filtering rows based on Multiple row factors
filter_rows=data_csv[(data_csv['store_name']=='Downtown') & (data_csv['product_id']==502)]
print(filter_rows)

# Filtering rows based on Date Range
filter_rows_date=data_csv[(data_csv['date']>='2025-10-02') & (data_csv['date']<='2025-10-04')]
print(filter_rows_date)

# Filtering based on High Valued Transaction
top_4_total=sorted(data_csv['total'],reverse=True)[3]
filter_rows_trans=data_csv[data_csv['total']>=top_4_total]
print(filter_rows_trans)

top_5=data_csv.sort_values(by='total',ascending=False).head(5)
print(top_5)
