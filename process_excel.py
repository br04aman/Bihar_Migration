import pandas as pd
import numpy as np

# Read the Excel file
df = pd.read_excel('DS-1000-D07-MDDS (1).XLSX', skiprows=4)

# Define column names based on the description
columns = [
    'State_code', 'District_code', 'Area_name', 'Area_residence',
    'Duration_residence', 'Age_group', 'Last_residence',
    'Total_migrants_persons', 'Total_migrants_males', 'Total_migrants_females',
    'Illiterate_persons', 'Illiterate_males', 'Illiterate_females',
    'Literate_persons', 'Literate_males', 'Literate_females',
    'Below_matric_persons', 'Below_matric_males', 'Below_matric_females',
    'Matric_persons', 'Matric_males', 'Matric_females',
    'Technical_diploma_persons', 'Technical_diploma_males', 'Technical_diploma_females',
    'Graduate_persons', 'Graduate_males', 'Graduate_females',
    'Technical_degree_persons', 'Technical_degree_males', 'Technical_degree_females'
]

# Rename columns
df.columns = columns

# Clean the data
# 1. Remove any leading/trailing whitespace from string columns
df = df.apply(lambda x: x.str.strip() if x.dtype == 'object' else x)

# 2. Convert numeric columns to appropriate data types
numeric_columns = [
    'Total_migrants_persons', 'Total_migrants_males', 'Total_migrants_females',
    'Illiterate_persons', 'Illiterate_males', 'Illiterate_females',
    'Literate_persons', 'Literate_males', 'Literate_females',
    'Below_matric_persons', 'Below_matric_males', 'Below_matric_females',
    'Matric_persons', 'Matric_males', 'Matric_females',
    'Technical_diploma_persons', 'Technical_diploma_males', 'Technical_diploma_females',
    'Graduate_persons', 'Graduate_males', 'Graduate_females',
    'Technical_degree_persons', 'Technical_degree_males', 'Technical_degree_females'
]

# Convert to numeric, errors='coerce' will convert invalid values to NaN
for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# 3. Replace NaN values with 0 for numeric columns
df[numeric_columns] = df[numeric_columns].fillna(0)

# 4. Convert codes to string type
df['State_code'] = df['State_code'].astype(str)
df['District_code'] = df['District_code'].astype(str)

# 5. Save the cleaned data to a new Excel file
output_file = 'Bihar_Migrants_Data_Cleaned.xlsx'
df.to_excel(output_file, index=False)

print(f'Data has been cleaned and saved to {output_file}')
print('\nFirst few rows of the cleaned data:')
print(df.head())

print('\nDataset Info:')
df.info()

# Print summary statistics for numeric columns
print('\nSummary Statistics for Numeric Columns:')
print(df[numeric_columns].describe())