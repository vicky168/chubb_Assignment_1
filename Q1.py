# Q1. Create a pandas DataFrame from the CSV and from Python lists/dicts.

import pandas as pd
import sys

# writing output into txt file
sys.stdout = open('./Outputs/Q1_output.txt', 'w')


# Reading DataSet or Extracting 
data_csv=pd.read_csv('./Datasets/sample.csv')
print(data_csv)

# Reading from List
store_ids=[1,2,3,4,5]
store_names=["Gayatri","Lakshmi","Sreejith","Nikhitha","Surya"]
products_category=["Vegetables","Stationary","Electronics","Clothing","Fitness"]

# Converting List into dictonary
list_dict=({
    "store_id":store_ids,
    "store_name":store_names,
    "product_category":products_category
})

# Converting dict to DataFrame
data_dict=pd.DataFrame(list_dict)
print(data_dict)
