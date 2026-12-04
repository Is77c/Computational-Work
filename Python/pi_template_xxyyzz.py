# -*- coding: utf-8 -*-
"""
Created on Thu Nov 28 14:25:52 2019

@author: amtrjs
"""

## Please don't change function names!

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

print(pi_nil(10000))



# Q1c
# pi_wallis(n):


# Q1d



# Q1e
# Add answers as comments:
#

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
