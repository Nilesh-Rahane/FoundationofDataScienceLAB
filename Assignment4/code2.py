import numpy as np
import pandas as pd

marks=[40,60,70,99,85,76,94,83,58]

# disply the Data
print(marks)
# diaply the mean of the Marks
Total_marks=0
Marks_length=len(marks)
for i in range(Marks_length):
    Total_marks+=marks[i]
mean=Total_marks/Marks_length
print("Average of the marks is:",mean)

# Display the Range of the marks
min_marks=marks[0]
for i in range(Marks_length):
    if marks[i]<min_marks:
        min_marks=marks[i]

max_marks=marks[0]
for i in range(Marks_length):
    if(marks[i]>max_marks):
        max_marks=marks[i]

print("range of the Marks is:",max_marks-min_marks)

# Display the Variance of the Marks
variance=-0
for i in range(Marks_length):
    variance+=(marks[i]-mean)**2

variance=variance/Marks_length
print("Variance of the Marks is:",variance)

# Display the Standard Deviation of the marks

Sd=np.sqrt(variance)
print("standard Deviation of The Marks is:",Sd)