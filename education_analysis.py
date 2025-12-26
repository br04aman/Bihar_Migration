import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Read the data
df = pd.read_csv("Bihar_Dis.csv", encoding="utf-8")

# Create district-wise summary for all metrics (only 'All ages' group)
district_summary = df[df['Age_group'] == 'All ages'].groupby('District').agg({
    'Total_migrants_males': 'sum',
    'Total_migrants_females': 'sum',
    'Illiterate_persons': 'sum',
    'Literate_persons': 'sum',
    'Below_matric_persons': 'sum',
    'Matric_persons': 'sum',
    'Graduate_persons': 'sum',
    'Technical_degree_persons': 'sum'
}).reset_index()

# Calculate total migrants and percentages
district_summary['Total_migrants'] = district_summary['Total_migrants_males'] + district_summary['Total_migrants_females']
district_summary['Male_percentage'] = (district_summary['Total_migrants_males'] / district_summary['Total_migrants'] * 100).round(2)
district_summary['Female_percentage'] = (district_summary['Total_migrants_females'] / district_summary['Total_migrants'] * 100).round(2)

# Calculate education level percentages
district_summary['Illiterate_percentage'] = (district_summary['Illiterate_persons'] / district_summary['Total_migrants'] * 100).round(2)
district_summary['Literate_percentage'] = (district_summary['Literate_persons'] / district_summary['Total_migrants'] * 100).round(2)
district_summary['Below_matric_percentage'] = (district_summary['Below_matric_persons'] / district_summary['Total_migrants'] * 100).round(2)
district_summary['Matric_percentage'] = (district_summary['Matric_persons'] / district_summary['Total_migrants'] * 100).round(2)
district_summary['Graduate_percentage'] = (district_summary['Graduate_persons'] / district_summary['Total_migrants'] * 100).round(2)
district_summary['Technical_degree_percentage'] = (district_summary['Technical_degree_persons'] / district_summary['Total_migrants'] * 100).round(2)

# Sort districts by total migrants
district_summary = district_summary.sort_values('Total_migrants', ascending=False)

# Print summary for top 10 districts
print('District-wise Migration Summary (Top 10 Districts):')
print(district_summary[['District', 'Total_migrants', 'Male_percentage', 'Female_percentage', 
                       'Illiterate_percentage', 'Literate_percentage', 'Graduate_percentage']].head(10))

# Create correlation matrix
corr_matrix = district_summary[['Total_migrants', 'Male_percentage', 'Female_percentage', 
                              'Illiterate_percentage', 'Literate_percentage', 'Graduate_percentage']].corr()

# Plot correlation heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Matrix of Migration Metrics')
plt.tight_layout()
plt.savefig('correlation_matrix.png')
plt.close()

# Plot education level distribution for top 5 districts
top5_districts = district_summary.head(5)

plt.figure(figsize=(12, 6))
x = np.arange(len(top5_districts))
width = 0.15

plt.bar(x - 2*width, top5_districts['Illiterate_percentage'], width, label='Illiterate')
plt.bar(x - width, top5_districts['Below_matric_percentage'], width, label='Below Matric')
plt.bar(x, top5_districts['Matric_percentage'], width, label='Matric')
plt.bar(x + width, top5_districts['Graduate_percentage'], width, label='Graduate')
plt.bar(x + 2*width, top5_districts['Technical_degree_percentage'], width, label='Technical Degree')

plt.xlabel('Districts')
plt.ylabel('Percentage')
plt.title('Education Level Distribution in Top 5 Districts by Migration')
plt.xticks(x, top5_districts['District'], rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig('education_distribution_top5.png')
plt.close()

# Print education level statistics
print('\nEducation Level Statistics for All Districts:')
print('Average Percentages:')
print(f"Illiterate: {district_summary['Illiterate_percentage'].mean():.2f}%")
print(f"Below Matric: {district_summary['Below_matric_percentage'].mean():.2f}%")
print(f"Matric: {district_summary['Matric_percentage'].mean():.2f}%")
print(f"Graduate: {district_summary['Graduate_percentage'].mean():.2f}%")
print(f"Technical Degree: {district_summary['Technical_degree_percentage'].mean():.2f}%")