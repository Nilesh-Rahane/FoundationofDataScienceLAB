import pandas as pd
import numpy as np
data=pd.read_csv("student_marks_cleaned.csv")
df=pd.DataFrame(data)
print(df)
mean=df["Marks"].mean()
print("Mean of the Marks column is:",mean)
mod=df["Marks"].mode()
print("Mode of the Marks column is:",mod)
median=df["Marks"].median()
print("Median of the Marks column is:",median)