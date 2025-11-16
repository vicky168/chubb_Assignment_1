# Q6. Complete a short hands-on test and an assignment to extend the pipeline.

import pandas as pd
import sys

# writing output into txt file
sys.stdout = open('./Outputs/Q6_output.txt', 'w')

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


# Generating sample DataSet to Extend the Pipline

new_csv = data_csv.sample(1000, replace=True, random_state=42).reset_index(drop=True)

# Assign new unique transaction_id
new_csv["transaction_id"] = range(1, 1001)
new_csv.to_csv("./Datasets/generated_sample.csv", index=False)
print(new_csv)


# Clean and Transforming
cleaned_new_csv=Clean_and_Transform(new_csv)


# Loading to JSON
cleaned_new_csv.to_json(
    './Outputs/Q6_cleaned_new_data.json',
    orient='records',
    indent=2,
    force_ascii=False,
    date_format="iso"
)


