import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Car_data.csv')
print(df.head())
plt.figure(figsize=(8, 5))
sns.histplot(x='RTO', y='Insurance', data=df, palette='viridis')
plt.title('Car Price Trend')
plt.xlabel('RTO')
plt.ylabel('Insurance')
plt.show()