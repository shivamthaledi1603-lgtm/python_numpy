import numpy as np
arr=np.array([0,1,3,5])
 # filter function
#fa = arr>35
"""fa = arr%2==1
new = arr[fa]
print(fa)
print(new) """  

# sort function
print(np.sort(arr)) 
arr1=np.array([[0,1],[5,4]])
print(np.sort(arr1))

# search in array

"""s = np.where(arr == 3) #just like we search in array
print(s)
s = np.where(arr1 %2== 1)
print(s)"""
 # search in sorted array
arr2=np.array([[0,1],[3,5]])
ss = np.searchsorted(arr2,1)
print(ss)
