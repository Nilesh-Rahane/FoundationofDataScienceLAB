import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Car_data.csv')
print(df.head())
heatmap_data = pd.crosstab(df['RTO'], df['Insurance'])
plt.figure(figsize=(8, 5))
sns.heatmap(heatmap_data, annot=True, cmap='viridis')
plt.title('RTO vs Insurance')
plt.xlabel('Insurance')
plt.ylabel('RTO')
plt.show()