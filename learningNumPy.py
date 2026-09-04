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
# a=np.arange(10, 30, 5)
# b=np.arange(0, 2, 0.3)
# print(a)
# print(b)
########################################
# from numpy import pi
# import matplotlib.pyplot as plt
# # np.linspace(0, 2, 9)
# x = np.linspace(0, 2 * pi, 100)        
# y= np.sin(x)
# plt.scatter(x,y)
# x1=np.linspace(0,10 , 200)
# y1 =2*x1+1
# plt.scatter(x1,y1)
# plt.show()
######## Basic operations #############
# a = np.array([20, 30, 40, 50])
# b = np.arange(1,5)
# c=a-b
# d=a*b
# e=a/b
# f=b**2
# a < 35
# A = np.array([[1, 1],
#               [0, 1]])
# B = np.array([[2, 0],
#               [3, 4]])
# g=A@B
# h=A.dot(B) 

# print(c, "\n",
#       d,"\n",
#      e, "\n",
#      f,"\n",
#      g,"\n",
#     h, "\n",
#     a < 35,"\n")
# print ( A.sum(),"\n",
#         B.min(axis=0),"\n",
#        A B.cumsum(axis=0),"\n" )

########################################
# A = np.arange(3)
# c=np.sqrt(A)
# B= np.array([2., -1., 4.])
# d=np.add(A, B)
# print (A,B,c,d)
########################################
# A = np.array([10, 20, 30, 40, 50])
# print(A[0],"\n",
#       A[2], "\n",
#       A[-1], A[-2], "\n",
#       A[1:4], "\n",
#       A[2:], "\n",
#       A[:3], "\n",
#       A[:], "\n",
#       A[0:5:2])
# B = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])
# #A[row, column]
# print(B[0,2],"\n",
#     B[:,1],"\n",
#     B[1,:],"\n",
#     B[:,:],"\n",
#     B[0:2, 1:3]


# )
########################################
# A = np.array([10, 20, 30, 40, 50,60])
# B=A.reshape(3,2)
# C=A.reshape(2,3)
# D=A.reshape(3, -1)

# print(B,C,D)
########################################
# A = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])

# B= A.flatten()

# print(B)
########################################
# A = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])
# B = A.ravel()

# print(B)
########################################
# A = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])
# B= A.transpose()
# print(B)
########################################
# axis=0 → هر ستون یک جواب
# axis=1 → هر سطر یک جواب
# A = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])
# B= A.sum(axis=0)
# C= A.sum(axis=1)
# D= A.min(axis=0)
# print(A,"\n",
#       B,"\n",
#       C,"\n",
#       D)
########################################

# A = np.array([10, 20, 30, 40, 50])
# print(A > 25)
# print(A[A > 25])
# print(A[A < 40])
# print(A[A == 30])
# print(A[A >= 30])
########################################
# A = np.array([10, 15, 20, 25, 30, 35, 40])
# print(A[(A > 15) & (A < 35)])
# print(A[(A < 15) | (A > 35)])
# print(A[~(A > 20)])
# print(A[(A > 10) & (A < 30)])
########################################
# A = np.array([10, 20, 30, 40, 50])
# print(A[[0, 2, 4]])
# B = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# print(B[[0, 2],[0,2]])
########################################
# A = np.array([1, 2, 3, 4])

# # print(A + 10)
# B = np.array([10, 20, 30,20])

# print(A + B)
#######################################
# A = np.array([1, 2, 3, 4])

# print(A + 10)
# B = np.array([1, 20, 30])

# print(A + B)
#######################################
# A = np.array([1, 2, 3, 4])

# B = A.view()

# B[0] = 100

# print(A)
# A = np.array([1, 2, 3, 4])

# B = A.copy()

# B[0] = 100

# print(A)
#######################################

# A = np.array([1, 2, 3])
# B = np.array([4, 5, 6])

# C = np.concatenate((A, B))

# print(C)
# A = np.array([
#     [1, 2],
#     [3, 4]
# ])

# B = np.array([
#     [5, 6],
#     [7, 8]
# ])


# # axis=0 → آرایه‌ها از بالا و پایین به هم وصل می‌شوند → سطرها اضافه می‌شوند
# # axis=1 → آرایه‌ها از چپ و راست به هم وصل می‌شوند → ستون‌ها اضافه می‌شوند

# C = np.concatenate((A, B), axis=0)

# print(C)

# C = np.concatenate((A, B), axis=1)

# print(C)
#######################################
# concatenate → اتصال در Dimension موجود
# stack       → ایجاد Dimension جدید
# A = np.array([1, 2, 3])
# B = np.array([4, 5, 6])
# print(np.stack((A, B)))
#######################################
# A = np.array([1, 2, 3])
# B = np.array([4, 5, 6])

# print(np.vstack((A, B)))
# print(np.hstack((A, B)))
#######################################
# A = np.array([1, 2, 3, 4, 5, 6])

# B = np.split(A, 2)

# # print(B)
# # print(np.split(A, 3))
# A = np.array([
#     [1, 2, 3, 4],
#     [5, 6, 7, 8]
# ])
# print(np.split(A, 2, axis=1))
# print (np.split(A, 2, axis=0))
#######################################
# A = np.array([10, 20, 30, 40, 50])
# print(np.mean(A))
# print(np.min(A))
# print(np.max(A))
# print(np.var(A))
# print(np.argmin(A))
# print(np.argmax(A))
#######################################


# A = np.array([10, 20, 30, 40, 50])
# print(np.percentile(A, 50))
# print(np.quantile(A, 0.5))
#######################################
# print(np.random.rand())
# print(np.random.rand(5))
# print(np.random.randint(1, 10))
# A = np.random.randint(1, 100, (3, 4))
# print(A)

#######################################
# print(np.random.randint(1, 10, 5))
# print(np.random.seed(100))

#######################################

# A = np.array([10, 20, 30, 40, 50])

# print(np.random.choice(A))
# print(np.random.choice(A, 3))
# np.random.choice(A, 3)
# print(np.random.choice(A, 3, replace=False))
#####################################
# # #np.where(     شرط      , اگر درست , اگر غلط )
# A = np.array([10, 20, 30, 40, 50])

# B = np.where(A > 25, 1, 0)

# print(B)
#####################################
#     #  حداقل   حداکثر
#     #     ↓       ↓
# #np.clip(A,      20,     40)
# A = np.array([10, 20, 30, 40, 50])

# B = np.clip(A, 20, 40)

# print(B)
#####################################
# A = np.array([10, 20, 20, 30, 30, 30, 40])

# print(np.unique(A))


# values, counts = np.unique(A, return_counts=True)

# print(values)
# print(counts)
#####################################

# A = np.array([40, 10, 50, 20, 30])
# print(np.sort(A))
# print(np.argsort(A))
#####################################
# A = np.array([10, 20, np.nan, 40])

# print(A)
# print(np.isnan(A))

# A = np.array([10, np.inf, 30, -np.inf])
# print(np.isinf(A))
# # یک نکته مهم
# A = np.array([10, 20, np.nan, 40])

# print(np.mean(A))
# print(np.nanmean(A))
#####################################
# A = np.array([
#     [1, 2],
#     [3, 4]
# ])

# print(np.linalg.det(A))
# B = np.linalg.inv(A)

# print(B)
# print(A @ B)
# [1,0]
# [0,1]
# np.linalg.det(A)
#####################################
# # x + 2y = 5
# # 3x + 4y = 11
# # A × X = B
# #     ↓
# #   solve
# #     ↓
# #     X
# A = np.array([
#     [1, 2],
#     [3, 4]
# ])

# B = np.array([5, 11])

# x = np.linalg.solve(A, B)

# print(x)

#####################################
# # 2D → diag() → گرفتن قطر اصلی

# # 1D → diag() → ساخت ماتریس قطری
# A = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])

# print(np.diag(A))

# B = np.array([1,2,3])
# print(np.diag(B))
#####################################
# #         x
# #       1  2  3
# # y=10  ●  ●  ●
# # y=20  ●  ●  ●
# x = np.array([1, 2, 3])
# y = np.array([10, 20])

# X, Y = np.meshgrid(x, y)

# print(X)
# print(Y)
# Z = X + Y

# print(Z)
#####################################
# # A
# # ↓
# # np.save()
# # ↓
# # data.npy
# # ↓
# # np.load()
# # ↓
# # B
# A = np.array([10, 20, 30, 40])

# np.save("data.npy", A)
# B = np.load("data.npy")

# print(B)
#####################################
# # یا برابر باشند
# # یا یکی از آنها 1 باشد
# A = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])

# B = np.array([10, 20, 30])
# # 10  20  30
# # 10  20  30

# print(A + B)
# #####################################
# A = np.array([10, 20, 30, 40])

# print(np.any(A > 35))
# print(np.all(A > 5))
#######################################