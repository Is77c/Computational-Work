# -*- coding: utf-8 -*-
"""
Created on Thu Nov 28 14:25:52 2019

@author: amtrjs
"""

## Please don't change function names!
import math
from random import random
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
def pi_euler1(n):
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    def closest_multiple_of_4(p):
        if p % 4 == 0:
            return p
        elif p % 4 == 1:
            return p - 1 if (p - (p - 1)) <= ((p + 3) - p) else p + 3
        elif p % 4 == 2:
            return p
        else:  # p % 4 == 3
            return p - 3 if (p - (p - 3)) <= ((p + 1) - p) else p + 1

    primes = []
    num = 2
    while len(primes) < n:
        if is_prime(num):
            primes.append(num)
        num += 1

    product = 1.0
    for p in primes:
        denominator = closest_multiple_of_4(p)
        product *= p / denominator

    return product*4


# Q2b
def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

def isPositivePrime(num):
    m = 1
    while True:
        calc = (4 * m) - 1
        if is_prime(calc) == False:
            m += 1
            continue
        if (calc > num):
            return False
        if (calc == num):
            return True
        m += 1

def isNegativePrime(num):
    m = 1
    while True:
        calc = (4 * m) + 1
        if is_prime(calc) == False:
            m += 1
            continue
        if (calc > num):
            return False
        if (calc == num):
            return True
        m += 1

def composites(num):
    divisor = 2
    while True:
        result = num / divisor
        if result < 2:
            return None
        if result == int(result):
            return [divisor, int(result)]
        divisor += 1

def pi_euler2(n):
    iters = []

    # print("Calculating the first", n, "terms of the series for pi using Euler's method:")
    divisor = 0

    for i in range(1, n+1):
        divisor += 1
        divisorNumber = 1/divisor
        if (i < 3):
            iters.append(divisorNumber)
            continue

        if isPositivePrime(i):
            iters.append(divisorNumber)
            continue

        if isNegativePrime(i):
            iters.append(-divisorNumber)
            continue

        compisitesList = composites(i)
        if compisitesList is None:
            print('No composites found for', i)
            iters.append(divisorNumber)
            continue

        # print('Composites for', i, 'are', compisitesList)
        first = compisitesList[0]
        firstValue = iters[first-1]
        second = compisitesList[1]
        secondValue = iters[second-1]
        # print('First:', first, 'Value:', firstValue, 'Second:', second, 'Value:', secondValue)

        if firstValue * secondValue > 0:
            iters.append(divisorNumber)
        else:
            iters.append(-divisorNumber)

    # print(n,iters)
    # print('==============================')

    output = 0
    for term in iters:
        output += term
    return output


# Q2c
euler1_approximations = []
euler2_approximations = []
for i in range(1, 500):
    euler1_approximations.append(pi_euler1(i))
    euler2_approximations.append(pi_euler2(i))

plt.plot(euler1_approximations, label="Euler's Method 1")
plt.plot(euler2_approximations, label="Euler's Method 2")
plt.legend()
plt.show()



# Q2d
def montecarlo(M):
    inside = sum((x - 0.5)**2 + (y - 0.5)**2 <= 0.25
    for x, y in ((random(), random()) for _ in range(M)))
    return 4 * inside / M
# print(montecarlo(10000000))


# Q2e
# (please comment this function out when you've
# completed this part and added your comment
def montecarlo_accuracy(eps):
    timetaken = 0
    M=1000
    while True:
        M = M*2
        pi_approx = montecarlo(M)
        timetaken += 1
        if abs(pi_approx - math.pi) < eps:
            break
    return timetaken, M, pi_approx


# Add answers as comments
#the number of iterations required to get a more precise approximation of pi grows exponentially.


##############
# Part 3 below
#
def gausslegendre(n):
    a = 1
    b = 1/math.sqrt(2)
    t = 1/4
    p = 1

    for _ in range(n):
        a_next = (a + b) / 2
        b = math.sqrt(a * b)
        t -= p * (a - a_next) ** 2
        a = a_next
        p *= 2

    pi_approx = ((a + b) ** 2) / (4 * t)
    return pi_approx

