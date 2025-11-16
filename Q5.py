# Q5. Build a mini ETL pipeline: read CSV → clean & transform → output JSON.
import pandas as pd
import sys

# writing output into txt file
sys.stdout = open('./Outputs/Q5_output.txt', 'w')

def Clean_and_Transform(data_csv):
        # Cleaning The Dataset

        # Checking the Missing Values
        print(data_csv.isnull())
        # counting the null values
        print(data_csv.isnull().sum())


        # Handling the Missing Values
        # Handling Missing Values in promo_code
        data_csv['promo_code'] = data_csv['promo_code'].fillna(data_csv['promo_code'].mode()[0])
        # Handling Missing Values in customer_id
        data_csv['customer_id']= data_csv['customer_id'].fillna(int(data_csv['customer_id'].mean()))
        print(data_csv)



        # Fixing data Types in DataSet
        # Before Fixing dataset 
        print(data_csv.dtypes)

        for col in data_csv.select_dtypes(include='object').columns:
            if col!='date':
                data_csv[col]=data_csv[col].astype('string')

        # After Fixing DataSet
        print(data_csv.dtypes)

        #drop duplicates
        data_csv=data_csv.drop_duplicates()

        #Cleaned Dataset
        print(data_csv)
        return data_csv

# Reading DataSet or Extracting 
data_csv=pd.read_csv('./Datasets/sample.csv')

# Clean and Transforming
cleaned_csv=Clean_and_Transform(data_csv)

# Loading to JSON
cleaned_csv.to_json(
    './Outputs/Q5_cleaned_data.json',
    orient='records',
    indent=2,
    force_ascii=False,
    date_format="iso"
)


