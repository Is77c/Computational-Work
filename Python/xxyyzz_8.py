
#Functions to import - you may not import additional functions.
from random import shuffle
from time import perf_counter
import matplotlib.pyplot as plt

#Part A Sorting

#Question A1 MergeSort Data
def mergesort(mylist):
    '''First␣we␣deal␣with␣lists␣of␣length␣1␣(or␣0)'''
    if len(mylist) <= 1:
        return mylist
    '''We␣split␣longer␣lists␣into␣two␣halves,
␣␣␣␣and␣send␣each␣half␣to␣be␣sorted.'''
    m = len(mylist) // 2
    l = mergesort(mylist[:m])
    r = mergesort(mylist[m:])
    '''Finally␣we␣put␣the␣two␣sorted␣lists␣back␣together,
␣␣␣␣interleaving␣them␣in␣the␣correct␣way.'''
    result = []
    i = j = 0
    while (len(result)<len(r)+len(l)):
        if l[i] < r[j]:
            result.append(l[i])
            i = i+1
        else:
            result.append(r[j])
            j = j+1
        if i == len(l) or j == len(r):
            result.extend(l[i:] or r[j:])
            break
    return result
time = []
for i in range (1,11):
    nonrandomlist = list(range(1, (2**i)+1))
    initialtime = perf_counter()
    shuffle(nonrandomlist)
    newlist = mergesort(nonrandomlist)
    finaltime = perf_counter()
    timetaken = finaltime - initialtime
    time.append(timetaken)
#print(time)




#Question A2 Mergesort Plot
x_vals = [2**i for i in range(1,11)]
y_vals = time
plt.figure()
plt.loglog(x_vals, y_vals)
#plt.show()


#Question A3 Insertionsort

def insertionsortFindIndex(ls, value):
    if len(ls) == 0:
        return 0
    index = 0
    while len(ls) > index and ls[index] < value:
        index = index + 1

    return index


def insertionsort(somelist):
    sortedlist = []
    while len(somelist) > 0:
        x = somelist.pop(0)
        index = insertionsortFindIndex(sortedlist, x)
        sortedlist.insert(index, x)

    return sortedlist


    



#Question A4 Insertsort Plot
insertionlist = [2**i for i in range(1,11)]
timetaken = []
for i in range(1,11):
    initialtime = perf_counter()
    unrandomlist = list((range(1, 2**i+1)))
    shuffle(unrandomlist)
    fixedlist = insertionsort(unrandomlist)
    finaltime = perf_counter()
    totaltime = finaltime - initialtime
    timetaken.append(totaltime)

print(insertionlist, timetaken)
plt.figure()
plt.loglog(insertionlist, timetaken)
#plt.show()


#Question A5 Countingsort Code

def countingsort(mylist):
    maximum = max(mylist)
    buckets = [[]]*(maximum+1)
    for x in mylist:
        if len(buckets[x]) == 0:
            buckets[x] = [x]
        else:
            buckets[x].append(x)
    output = []
    for bucket in buckets:
        for x in bucket:
            output.append(x)
    return output


#Question A6 Countingsort Efficiency
A = [1,2,3]
B = [1,10000, 100000]


#Question B7 triple_riffle

def triple_riffle(mylist):
    third = int((len(mylist))/3)
    twothirds = 2*third
    output = []
    A = mylist[:third]
    B = mylist[third:twothirds]
    C = mylist[twothirds:]
    for i in range (0, len(A)):
        output.append(C[i])
        output.append(B[i])
        output.append(A[i])
    if len(C)!=len(B):
        for i in range(len(A),len(C)):
            output.append(C[i])
    return output

    
#Question B8 triple_riffle_repeat

def triple_rifflerepeat(mylist,n):
    shuffled = mylist.copy()
    for i in range(n):
        shuffled = triple_riffle(shuffled)
    return shuffled

    
    
#Question B9 triple_riffle period

def period(k):
    original = list(range(k))
    shuffled = original.copy()
    n = 0
    while True:
        shuffled = triple_riffle(shuffled)
        n += 1
        if shuffled == original:
            return n

# for i in range(1, 21):
    # print(f"Period of {i} is {period(i)}")

    

#Question B10 triple_riffle analysis
#For small values of k, the period is mostly equal to k, but larger values of k can be below or equal to k.
