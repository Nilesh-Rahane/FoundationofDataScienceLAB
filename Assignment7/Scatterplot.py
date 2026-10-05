import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Car_data.csv')
print(df.head())
plt.figure(figsize=(8, 5))
sns.stripplot(
    x='RTO',
    y='Insurance',
    data=df,
    jitter=True
)
plt.title('RTO vs Insurance')
plt.xlabel('RTO')
plt.ylabel('Insurance')
plt.show()