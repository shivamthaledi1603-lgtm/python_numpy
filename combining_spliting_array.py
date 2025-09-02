import numpy as np
a=[10,20,30]
b=[40,50,80]
#print(a+b)
# in numpy if we add two array it will add so numpy give method for concatination to combine two arrays

"""arr1 = np.array(a)
rr2 = np.array(b)
arr = np.concatenate([arr1,  arr2],axis=0)
print(arr)"""
# concatenation in 2d data is of two types horizontal by default and vertical 
arr1 = np.array([a,b])
"""arr2 = np.array([b,a])
print(arr1)
print(arr2)
print(np.concatenate([arr1,arr2],axis =0)) #horizontal concatenate rowwise 
print(np.concatenate([arr1,arr2],axis =1)) #vertical concatenate coloumnswise similar to joins
print(np.hstack([arr1,arr2]))  # horizontal function
print(np.vstack([arr1,arr2])) """  # vertical concatenation
"""print(a[1])
print(arr1)
print(arr1[2])
print(arr1[1:2])
b=np.array_split(a,2) 
print(b)
print(b[1])
print(b[0]) """
c = np.array_split(arr1,2)
print(c)
print(c[1]) # split donot use much in data analytics so we donot use it 

 

