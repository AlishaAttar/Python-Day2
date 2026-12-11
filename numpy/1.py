import numpy as np
marks=np.array([78,45,67,88])
avg=marks.mean()
print("Avg:",avg)

#create two dimensional array
marks=np.array([[90,45,43,56],
                [33,45,65,89],
                [89,33,45,23],
                [68,68,76,99]])
print(marks)

print(marks.ndim) # dimension
print(marks.shape) #number of rows and columns
print(marks.size) #total number of elements
print(marks.dtype) #data type of the array

#Array creation function
print(np.zeros((3,3)))
print(np.ones((2,5)))
print(np.arange(1,16))
print(np.linspace(0,100,5))

#indexing and slicing
print(marks[0])
print(marks[:,0]) #marks of the first subject
print(marks[1,2]) #second student third subject
print(marks[0:2,:])#marks of first two studemts


#
print (marks)
print(marks+5)
print(marks*2)
print(marks-10)
print(marks/2)

#axis operations
print(marks.mean(axis=0)) #subject wise avg
print(marks.mean(axis=1)) #student wise avg