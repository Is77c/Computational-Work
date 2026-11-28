
#MATH1013 Template file Week 7

#Do not import any modules or functions this week!

#Q1 Caesar Cypher


from email.mime import message


def NumericalCaesar(L,n):
    for i in range(len(L)):
        L[i] = (L[i] + n) % 26
    return L
# print(NumericalCaesar([2,21,7], 17))

#Q2 Alphabetical Caesar

#Use the following list
AlphabetList = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

def WordCaesar(S,n):
    Slist = list(S)
    for i in range(len(Slist)):
        Slist[i] = AlphabetList[(AlphabetList.index(Slist[i]) + n) % 26]
    return Slist
# print(WordCaesar("bug", 17))


#Q3 Transposition Cypher
def Transposition(KeyList,PlainText):
    if len(KeyList) != len(PlainText):
        return "KeyList and PlainText must be of the same length."
    PlainList = list(PlainText)
    for i in range(len(KeyList)):
        PlainList[KeyList[i]] = PlainText[i]
    return PlainList
# print(Transposition([2,4,0,1,3,5], "python"))

#Q4 Transposition Cypher

def TranspositionDecrypt(KeyList,CypherText):
    if len(KeyList) != len(CypherText):
        return "KeyList and CypherText must be of the same length."
    D = [' '] * len(CypherText)
    for i in range(0,len(KeyList)):
        print("KeyList[i]:", KeyList[i], "CypherText[i]:", CypherText[i])
        D[KeyList[i]] = CypherText[i]
    return D
# print(TranspositionDecrypt([2,4,0,1,3,5], "topyhn"))


#Q5 Converting messages to numbers

#'''You may wish to writeand call a function converting a list representing a number in base 128 
#to decimal.'''


def MessageConvert(message):
    output = 0
    power = len(message) - 1
    for i in range(0,len(message)):
        print(output, power)
        asc = ord(message[i])
        output = output + asc*(128**power)
        power = power - 1

    return output


#Q6 Converting numbers to messages
     
def MessageReConvert(number):
    maxPower = 1
    while(maxPower <= number):
        maxPower = maxPower * 128

    output = []
    while(maxPower >= 1):
        ascii = int(number / maxPower)
        output.append(chr(ascii))
        number = number - (ascii * maxPower)
        maxPower = maxPower / 128

    return ''.join(output)

#Q7 Toy RSA Encryption

def ToyRSAEncrypt(M):
#     ​Write a toy RSA function ToyRSAEncrypt(M) which encrypts a number M, using an RSA system with public key n=988027
#  and a = 303397
#  and private key k = 13
# . With input 2 your functions should return output 894303.
    # return k*a + b*phi
    # return phi
    a = 303397
    n = 988027
    k = 13
    encrypted = (M ** a) % n
    return encrypted





    



#Q8 ToyRSA Decryption
def ToyRSADecrypt(N):
    a = 303397
    n = 988027
    k = 13
    decrypted = (N ** k) % n
    return decrypted
print(ToyRSADecrypt(894303))
