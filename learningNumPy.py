#pip install numpy
import numpy as np
# print(np.__version__)
########################################
# a=np.array([1,2,3,4])               #1D

# print("1D",a)



# b=np.array([[1,2,3,4],
#           [5,6,7,8]]
#          )                          #2D
# print("2D",b)



# c=np.array([[[1,2,3,4],
#           [6,7,8,9]],
#           [[1,2,3,4],
#            [5,6,7,8]]])             #3D
# print("3D",c)
########################################
# a = np.arange(15).reshape(3, 5)
# print(a.dtype, "\n",
#       a.size, "\n",
#       a.shape, "\n",
#       a.ndim, "\n",
#       a.dtype.name, "\n",
#       a.itemsize,type(a))

########################################
# a=np.zeros((3, 4))
# b=np.ones((2, 3, 4), dtype=np.int16)
# c=np.empty((2, 3))
# print(a,b,c)
########################################
a=np.arange(10, 30, 5)
b=np.arange(0, 2, 0.3)
print(a)
print(b)
########################################
# from numpy import pi
# np.linspace(0, 2, 9) 
# x = np.linspace(0, 2 * pi, 100)        
# f = np.sin(x)
# print(f)
########################################
# a=np.arange(3)
# b=np.arange(12).reshape(6,2)
# c=np.arange(12).reshape(2,3,2)
# print(a, "\n")
# print(b,"\n")
# print(c,"\n")
########################################
# a = np.array([20, 30, 40, 50])
# b = np.arange(4)
# print(a+b)
# print(a-b)
# print(a*b)
# print(b**2)
# print(np.sin(a))
# print(a<35)
# ########################################
# A = np.array([[1, 1],
#               [0, 1]])
# B = np.array([[2, 0],
#               [3, 4]])
# A * B   
# A @ B   
# A.dot(B)
########################################
# rg = np.random.default_rng(1)  
# a = np.ones((2, 3), dtype=float)
# b = rg.random((2, 3) )
# a *= 3
# print(a)
# a *=b
# print(a)
# a+=b
# print(a)
# print(a.dtype.name)
#########################################
# rg = np.random.default_rng(1)
# a = rg.random((2, 3))
# print(a)
#########################################
# b = np.arange(12).reshape(3, 4)

# print(b.sum())
# print(b.min())
# print(b.cumsum(axis=1))