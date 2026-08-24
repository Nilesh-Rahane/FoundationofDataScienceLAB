import numpy as np
import pandas as pd

# load the dataset
data=pd.read_csv("Car_data.csv")
# convert the Dataset into DataFrame
df=pd.DataFrame(data)
print(df)
#diaply the first 5 rows of the dataset
print(df.head())
# display thesummary of the dataset
print(df.describe())

# display the column name of the dataset
print(df.columns)

# display the minPrice 
min_price=df["Min Price (Lakh)"].min()
print("minimum price:",min_price)

# display the maxPrice
max_price=df["Min Price (Lakh)"].max()
print("Maximum Price:",max_price)

# display the range of the price
range_price=max_price-min_price
print("Range of the price:",range_price)


# mean of the Price
mean_price=df["Min Price (Lakh)"].mean()
print("Average of the Price is:",mean_price)

# display the variance of the price
variance_price=df["Min Price (Lakh)"].var()
print("variance of the price is:",variance_price)

# display the SD of the price
Sd=df["Min Price (Lakh)"].std()
print("Standard Deviation is:",Sd)

#display the Coefficient of the Price
coefficient=(Sd*100)/mean_price
print("Coefficient of the Price is:",coefficient)

