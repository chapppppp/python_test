# import numpy as np
array = []
x = int(input("input x : "))
y = int(input("input y : "))
z = int(input("input z : "))
for i in range(x):
    array2 = []
    for j in range(y):
        array3 = []
        for k in range(z):
            n = i + j + k
            if n % 2 == 0:
                array3.append(n)
            else:
                array3.append(1)
        array2.append(array3)
    array.append(array2)
print(array)



while True:
    InputAxis = input("show array along x, y, z ").strip().lower()
    if InputAxis == "x":
        while True:
            y2 = int(input("input y : "))
            z3 = int(input("input z : "))
            if y2 >= 0 and y2 < y and z3 >= 0 and z3 < z:
                break
        for i in range(x):
            print(array[i][y2][z3])

    elif InputAxis == "y":
        x1 = int(input("input x : "))
        z3 = int(input("input z : "))
        if x1 >= 0 and x1 < x and z3 >= 0 and z3 < z:
            for j in range(y):
                print(array[x1][j][z3])

    elif InputAxis == "z":
        x1 = int(input("input x : "))
        y2 = int(input("input y : "))
        if x1 >= 0 and x1 < x and y2 >= 0 and y2 < y:
            for k in range(z):
                print(array[x1][y2][k])

    elif InputAxis == "exit":
        break



# print("1 x line (given y,z) -> grid[0..x-1][y][z]")
# print("2 y line (given x,z) -> grid[x][0..y-1][z]")
# print("3 z line (given x,y) -> grid[x][y][0..z-1]")
