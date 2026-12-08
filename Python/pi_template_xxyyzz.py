# -*- coding: utf-8 -*-
"""
Created on Thu Nov 28 14:25:52 2019

@author: amtrjs
"""

## Please don't change function names!
import math
import matplotlib.pyplot as plt
########
# Part 1
# 

# Q1a
def pi_gl(n):
    x=3
    pi4 = [1]
    sumpi4 = []
    for _ in range(n):
        pi4.append(1/x)
        x = x+2
    for i in range(len(pi4)):
        sumpi4.append((((-1)**(i))*pi4[i]))
    pi = 4*sum(sumpi4)
    return pi

# print(pi_gl(10000))




# Q1b
def pi_nil(n):
    decimals = []
    for i in range(1, n+1):
        quotient = (4*(-1)**(i+1))/(2*i*((2*i)+1)*((2*i)+2))
        decimals.append(quotient)
    pi = 3+sum(decimals)
    return pi

# print(pi_nil(10000))



# Q1c
def pi_wallis(n):
    approxsum = []
    for i in range(1, n+1):
        approxsum.append((2*i/(2*i-1))*(2*i/(2*i+1)))
    pi = 2*math.prod(approxsum)  
    return pi
# print(pi_wallis(3))

# Q1d
pi_gl_error = []
for i in range(1, 501):
    pi_gl_error.append(pi_gl(i)-math.pi)
pi_nil_error = []
for i in range(1, 501):
    pi_nil_error.append(pi_nil(i)-math.pi)
# print(pi_nil_error)
pi_wallis_error = []
for i in range(1, 501):
    pi_wallis_error.append(pi_wallis(i)-math.pi)
# print(pi_wallis_error)
plt.figure()
plt.plot(pi_gl_error, label="Gregory-Leibniz")
plt.plot(pi_nil_error, label="Nilakantha")
plt.plot(pi_wallis_error, label="Wallis")
plt.legend()
plt.show()
# Q1e
# Add answers as comments:
# Nilakantha converges the fastest, then Wallis, then Gregory-Leibniz.

########
# Part 2
#

# Q2a 
# def pi_euler1(n):



# Q2b
# def pi_euler2(n):



# Q2c
#




# Q2d
# def montecarlo(M):




# Q2e
# (please comment this function out when you've
# completed this part and added your comment
# def montecarlo_accuracy(eps):


# Add answers as comments
#


##############
# Part 3 below
#
