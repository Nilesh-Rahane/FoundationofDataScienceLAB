import numpy as np
import pandas as pd

# All numpy Operation by manual method
list=[1,3,2,4,7,6,5,8,9]
print("Original List:",list)

#mean of the list 
sum=0
length=len(list)
for i in list:
    sum+=i
mean=sum/length
print("Mean of the list:",mean)

# median of the list
for i in list:
    for j in range(i+1,length):
        if list[i]>list[j]:
            list[i],list[j]=list[j],list[i]

if(length%2==0):
    median=(list[length//2-1]+list[length//2])/2
else:
    median=list[length//2]
print("Median of the list:",median)


list1=["yes","no","yes","no","no","no","yes","yes"]

print("Original list1:",list1)

# mod of the list1
countyes=0
countno=0
for i in list1:
    if(i=="yes"):
        countyes+=1
    else:
        countno+=1
if(countyes>countno):
    print("Mod of thr list1 is:",countyes)
else:
    print("mod of the list1 is:",countno)


# All numpy operation by using numpy method
list2=[1,3,2,4,7,6,5,8,9]
print("Original List2:",list2)
mean=np.mean(list2)
print("Mean of the list2 is:",mean)
median=np.median(list2)
print("Median of the list 2 is:",median)
list3=[1,3,2,4,7,6,5,8,9]
mod=np.mod(list3,3)
print("Mod of the list3 is:",mod)