def pi_gl(n):
    x=3
    pi4 = [1]
    sumpi4 = []
    for _ in range(n):
        pi4.append(1/x)
        x = x+2
    for i in range(len(pi4)):
        sumpi4.append((((-1)**(i+1))*pi4[i]))
    pi = 4*sum(sumpi4)
    return abs(pi)

print(pi_gl(10000))
