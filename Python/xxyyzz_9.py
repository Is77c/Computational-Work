# I have put some assert statements at the end of each section to help you 
# check your work. If you want to use them, just remove the leading # character
# from each line to uncomment them.
import box
# Exercise 9A
def minor(A, n, m):
    x = []
    for i in range(len(A)):
        if i != n:
            row = []
            for j in range(len(A[i])):
                if j != m:
                    row.append(A[i][j])
            x.append(row)
    return x
assert minor([[1, 2, 3], [0, 4, 5], [7, 8, 9]], 0, 0) == [[4, 5], [8, 9]], f"Minor incorrect but got {minor([[1, 2, 3], [0, 4, 5], [7, 8, 9]], 0, 0)}"
assert minor([[1, 2, 3], [0, 4, 5], [7, 8, 9]], 1, 0) == [[2, 3], [8, 9]], f"Minor incorrect but got {minor([[1, 2, 3], [0, 4, 5], [7, 8, 9]], 1, 0)}"
def determinant(A):
    if len(A)==1:
        return A[0][0]

    # if len(A)==3:
    #     a = A[0][0]
    #     b = A[0][1]
    #     c = A[0][2]

    #     aMinor = minor(A,0,0)
    #     aMinorDet = determinant(aMinor)
    #     aMinorDetMult = a * aMinorDet

    #     bMinor = minor(A,0,1)
    #     bMinorDet = determinant(bMinor)
    #     bMinorDetMult = b * bMinorDet

    #     cMinor = minor(A,0,2)
    #     cMinorDet = determinant(cMinor)
    #     cMinorDetMult = c * cMinorDet

    #     # print ('a', a, aMinor, aMinorDet, aMinorDetMult)
    #     # print ('b', b, bMinor, bMinorDet, bMinorDetMult)
    #     # print ('c', c, cMinor, cMinorDet, cMinorDetMult)

    #     return aMinorDetMult - bMinorDetMult + cMinorDetMult

    topRow = A[0]

    total = 0
    multiplier = 1
    for index, topRowEntry in enumerate(topRow):
        minorValue = minor(A,0,index)
        minorDet = determinant(minorValue)
        minorDetMult = topRowEntry * minorDet

        total = total + (minorDetMult * multiplier)
        multiplier = multiplier * -1

    return total


assert determinant([[6]]) == 6, f"Determinant incorrect but got {determinant([[6]])}"
assert determinant([[1, 2], [3, 4]]) == -2, f"Determinant incorrect but got {determinant([[1, 2], [3, 4]])}"
assert determinant([[1, 2, 3], [0, 4, 5], [7, 8, 9]]) == -18, f"Determinant incorrect but got {determinant([[1, 2, 3], [0, 4, 5], [7, 8, 9]])}"
assert determinant([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 0, f"Determinant incorrect but got {determinant([[1, 2, 3], [4, 5, 6], [7, 8, 9]])}"
assert determinant([[3, 1, 4, 2], [-1, 1, 0, 2], [0, 0, -2, 1], [1, 2, 0, 1]]) == 36, f"Determinant incorrect but got {determinant([[3, 1, 4, 2], [-1, 1, 0, 2], [0, 0, -2, 1], [1, 2, 0, 1]])}"

# Exercise 9B
def gradient_estimator(data):
    S = len(data)
    xy = []
    x = []
    y = []
    x2 = []
    for i in range(0, S):
        xy.append(data[i][0]*data[i][1])
        x2.append((data[i][0])**2)
        x.append(data[i][0])
        y.append(data[i][1])
    sumx = sum(x)
    sumy = sum(y)
    sumxy = sum(xy)
    sumx2 = sum(x2)
    m = (S * sumxy - ((sumx)*(sumy)))/(S*sumx2-(sumx)**2)
    return m



assert gradient_estimator([(1, 2), (2, 3), (3, 5), (4, 4)]) == 0.8, f"Gradient estimator incorrect but got {gradient_estimator([(1, 2), (2, 3), (3, 5), (4, 4)])}"
assert gradient_estimator([(0, 0), (1, 1), (2, 4), (3, 9)]) == 3.0, f"Gradient estimator incorrect but got {gradient_estimator([(0, 0), (1 , 1), (2, 4), (3, 9)])}"

# (ii) henon_points
a = 1.4
b = 0.3
henon_points = [(0, 0)]
for i in range(0, 10**5):
    x = henon_points[i][0]
    y = henon_points[i][1]
    new_x = 1 - a * (x**2) + y
    new_y = b * x
    henon_points.append((new_x, new_y))
# print(henon_points)
# import matplotlib.pyplot as plt
# plt.scatter([x[0] for x in henon_points], [x[1] for x in henon_points], s=0.1)
# plt.show()


# (iii) henon_dimension
