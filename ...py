# # # # # import numpy as np
# # # # # import matplotlib.pyplot as plt

# # # # # def my_num_diff(f, a, b, n, option):
# # # # #     if option == "forward":
# # # # #         h = (b - a) / (n - 1)
# # # # #         X = np.linspace(a, b-h, n-1)
# # # # #         df = (f(X + h) - f(X)) / h
# # # # #         return [df, X]
# # # # #     elif option == "backward":
# # # # #         h = (b - a) / (n - 1)
# # # # #         X = np.linspace(a+h, b, n-1)
# # # # #         df = (f(X) - f(X - h)) / h
# # # # #         return [df, X]
# # # # #     elif option == "central":
# # # # #         h = (b - a) / (n - 1)
# # # # #         X = np.linspace(a+h, b-h, n-2)
# # # # #         df = (f(X + h) - f(X - h)) / (2 * h)
# # # # #         return [df, X]
# # # # #     else:
# # # # #         raise ValueError("Invalid option. Choose either 'forward', 'backward', or 'central'.")

# # # # # x = np.linspace(0, 2*np.pi, 100)
# # # # # f = lambda x: np.sin(x)
# # # # # [dyf, Xf] = my_num_diff(f, 0, 2*np.pi, 10, "forward")
# # # # # [dyb, Xb] = my_num_diff(f, 0, 2*np.pi, 10, "backward")
# # # # # [dyc, Xc] = my_num_diff(f, 0, 2*np.pi, 10, "central")

# # # # # plt.figure(figsize=(12, 8))
# # # # # plt.plot(x, np.cos(x), label="analytic")
# # # # # plt.plot(Xf, dyf, label="forward")
# # # # # plt.plot(Xb, dyb, label="backward")
# # # # # plt.plot(Xc, dyc, label="central")
# # # # # plt.legend()
# # # # # plt.title("Analytic and Numerical Derivatives of Sine")
# # # # # plt.xlabel("x")
# # # # # plt.ylabel("y")
# # # # # plt.show()
# # # import numpy as np

# # # # def my_int_calc(f,f0,a,b,N,option):
# # # #     x_arr = np.linspace(a,b,N) # Create N equally spaced points between a and b
# # # #     if option == "rect": # Rectangle Rule
# # # #         I = f0 + np.sum((b-a)/N * f(x_arr))
# # # #     elif option == "trap": # Trapezoidal Rule
# # # #         term1 = 0.5*(f(a) + f(b))  
# # # #         term2 = np.sum(f(x_arr[1:-1]))
# # # #         I = f0 + (b-a)/N*(term1 + term2)
# # # #     elif option == "simp": # Simpson's Rule
# # # #         term1 = f(a) + f(b)
# # # #         term2 = np.sum(f(x_arr[1:-1:2]))
# # # #         term3 = np.sum(f(x_arr[2:-1:2]))
# # # #         I = f0 + (b-a)/(3*N)*(term1 + 2*term2 + 4*term3)
# # # #     return I
# # # def my_num_calc(f,a,b,n,option):
# # #     x_arr = np.linspace(a,b,n) # Create n equally spaced points between a and b
# # #     if option == "rect": # Rectangle Rule
# # #         term1 = 0.5*(f(x_arr[0:-1])+f(x_arr[1:])) # Right endpoint in each interval
# # #         I = np.sum((b-a)/n * term1)
# # #     elif option == "trap": # Trapezoidal Rule
# # #         term1 = 0.5*(f(a) + f(b))  
# # #         term2 = np.sum(f(x_arr[1:-1]))
# # #         I = (b-a)/n*(term1 + term2)
# # #     elif option == "simp": # Simpson's Rule
# # #         term1 = f(a) + f(b)
# # #         term2 = np.sum(f(x_arr[1:-1:2]))
# # #         term3 = np.sum(f(x_arr[2:-1:2]))
# # #         I = (b-a)/(3*n)*(term1 + 2*term2 + 4*term3)
# # #     return I
# # # f = lambda x: x**2
# # # my_num_calc(f, 0, 1, 3, "rect")
# # # print(my_num_calc(f, 0, 1, 3, "rect")
# # # )

# # import cartopy.crs as ccrs
# # import matplotlib.pyplot as plt
# # # %matplotlib inline
# # In [2]: plt.figure(figsize = (12, 8))
# # ax = plt.axes(projection=ccrs.PlateCarree())
# # ax.coastlines()
# # ax.gridlines(draw_labels=True)
# # plt.show()


# import numpy as np
# from scipy import optimize
# f = lambda x:(np.cos(x))**4 - x
# r = optimize.fsolve(f, -2)
# print("r =", r)
# # Verify the solution is a root
# result = f(r)
# print("result=", result)
import numpy as np
import numpy.polynomial.polynomial as poly
import matplotlib.pyplot as plt
# r=np.pi
def my_lagrange(x, y, X):
    n = len(x)
    Y = 0
    
    for i in range(n):
        L = 1.0
        for j in range(n):
            if j != i:
                L *= (X - x[j]) / (x[i] - x[j])
        Y += y[i] * L
    
    return Y
x = [0, 1, 2, 3, 4]
y = [2, 1, 3, 5, 1]
X = np.linspace(0, 4, 101)
plt.figure(figsize = (10,8 ))
plt.plot(X, my_lagrange(x, y, X), "b", label = "interpolation")
plt.plot(x, y, "ro", label = "data points")
plt.xlabel("x")
plt.ylabel("y")
plt.title(f"Lagrange Interpolation of Data Points")
plt.legend()

plt.show()

import numpy as np 
