import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:
    # Read the cleaned data
    df = pd.read_excel('Bihar_Migrants_Data_Cleaned.xlsx')
    print('Available columns:', df.columns.tolist())

    # Calculate total population for each district
    if 'Total_migrants_males' in df.columns and 'Total_migrants_females' in df.columns:
        df['Total'] = df[['Total_migrants_males', 'Total_migrants_females']].sum(axis=1)
    else:
        print('Error: Total_migrants_males and/or Total_migrants_females columns not found in the dataset')
        exit(1)

    # Set figure style
    plt.style.use('default')

    # 1. Distribution of Total Population
    plt.figure(figsize=(10, 6))
    plt.hist(df['Total'], bins=30, edgecolor='black')
    plt.title('Distribution of Total Migrants across Districts')
    plt.xlabel('Total Migrants')
    plt.ylabel('Frequency')
    plt.savefig('migrants_distribution.png')
    plt.close()

    # 2. Education Level Distribution
    education_cols = [
        'Illiterate_persons',
        'Below_matric_persons',
        'Matric_persons',
        'Graduate_persons',
        'Technical_diploma_persons',
        'Technical_degree_persons'
    ]
    available_edu_cols = [col for col in education_cols if col in df.columns]
    
    if available_edu_cols:
        total_by_education = df[available_edu_cols].sum()
        plt.figure(figsize=(10, 6))
        total_by_education.plot(kind='bar')
        plt.title('Distribution of Migrants by Education Level')
        plt.xlabel('Education Level')
        plt.ylabel('Number of Migrants')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('education_distribution.png')
        plt.close()
    else:
        print('Error: No education columns found in the dataset')

    # 3. Top 10 Districts with Highest Migration
    if 'Area_name' in df.columns:
        top_districts = df.groupby('Area_name')['Total'].sum().nlargest(10)
        plt.figure(figsize=(10, 6))
        top_districts.plot(kind='bar')
        plt.title('Top 10 Districts by Total Migrants')
        plt.xlabel('District')
        plt.ylabel('Total Migrants')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('top_districts.png')
        plt.close()
    else:
        print('Error: Area_name column not found in the dataset')

    # 4. Gender Distribution
    gender_total = df[['Total_migrants_males', 'Total_migrants_females']].sum()
    plt.figure(figsize=(8, 8))
    plt.pie(gender_total, labels=['Male', 'Female'], autopct='%1.1f%%')
    plt.title('Gender Distribution of Migrants')
    plt.savefig('gender_distribution.png')
    plt.close()

    print('Visualizations have been generated and saved as PNG files.')

except Exception as e:
    print(f'Error occurred: {str(e)}')