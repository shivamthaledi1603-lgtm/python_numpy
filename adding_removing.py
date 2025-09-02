import numpy as np
a=np.array([20,40,60,80])
# print(np.append(a,90))""" # append in 1D array
 # append in 2D array
a2=np.array([[20,40],[60,80]])
#print(np.append(a2,[90,100])) # it will add no. by converting 2D into 1D array

"""print(np.insert(a,[2],[100,70])) #insert in 1d multiple value at a time
print(a)
print(np.insert(a,3,[90,110]))"""

#insert in 2D ARRAY
"""print(np.insert(a2,1,[50,60],axis = 0))  # insert in rows
print(np.insert(a2,2,60,axis=1)) # insert in col
print(np.insert(a2,[1],[125,135])) """#  insert in 2d array normally by converting in 1d array

print(np.delete(a2,1))
print(np.delete(a2,1,axis =1)) #delete col wise
print(np.delete(a2,1,axis =0)) #delete row wise



