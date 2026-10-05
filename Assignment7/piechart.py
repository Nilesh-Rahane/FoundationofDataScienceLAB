import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Car_data.csv')
print(df.head())
rto_count = df['RTO'].value_counts()
plt.figure(figsize=(8, 5))
plt.pie(
    rto_count,
    labels=rto_count.index,
    autopct='%1.1f%%',
    startangle=90
)
plt.title('Cars by RTO')
plt.show()