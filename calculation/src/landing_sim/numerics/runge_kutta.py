import matplotlib.pyplot as plt
from math import sin, cos
from scipy.integrate import odeint

#Approximation of the differential equation via Runge-Kutta

#defining the differencial equation
f = lambda y, x: -sin(x)


#y = lambda x: cos(x) #y is the correct equation, used to check the accuracy of the approximation

#approximating 50 points every 1/5 steps
X = [n / 5 for n in range(50)]

#plotting the function f with 1 being the starting position and x being the approximation of the function f
Y = odeint(f, 1, X)


#y_richtig = [y(x) for x in X] #used to plot the correct function


#plotting the function(s) for testing
plt.plot(X, Y, "o", color="red")
#plt.plot(X, Y, color="red") #for a continuous curve instead of individual points
#plt.plot(X, y_richtig, color='blue') #plotting the correct function to check the accuracy
plt.show()