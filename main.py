import math
import random
from rich import print
from sympy import randprime

def getPrime(size):
    #return random.choice([13,19,5,7,3,11])
    return randprime(2**size,2**(size+1))

def str_to_num(s):
    return int.from_bytes(s.encode('ascii'), 'big')

def num_to_str(n):
    length = (n.bit_length() + 7) // 8
    return n.to_bytes(length, 'big').decode('ascii')



def multiplicativeInverse(a,n): #Extended euclidean algorithm basically
    t=0
    newt= 1
    r=n
    newr=a

    while newr != 0:
        quotient = r//newr
        t,newt = newt,t-quotient*newt
        r,newr = newr,r-quotient*newr
    if r>1:
        return -1
    if t<0:
        t+=n
    return t


s = int(input("Key bitlength: "))

p,q = getPrime(s),getPrime(s)  # a proper implementation would make sure n>msg but it doesn't really matter with numbers this large

n=p*q #hard to factorize

r = (p-1)*(q-1)//(math.gcd(p-1,q-1)) #same as math.lcm(p-1,q-1) just the more explicit formula, you could use the Euler totient function which is just (p-1)(q-1) but it doesn't really matter

e = 65537 #this is because it's a prime so gcd(e,r)=1, and e is a fermat prime meaning it's 2^16+1 which means taking m^e is just doing ((((m)^2)^2)^2)^2)*m

d=multiplicativeInverse(e,r)


print(f"[bold grey]p:{p},q:{q}[/],[bold yellow]n:{n},e:{e}[/],[bold green]r:{r},d:{d}[/]")

msg = str_to_num(input("Input Message: "))

encrypted = pow(msg,e,n) #can be calculated more quickly with squaring but i don't care about performence here

print(f"Encrypted Message: [italic red]{encrypted}[/]")

decrypted = pow(encrypted,d,n)

print(f"Decrypted Message: [italic green]{decrypted}[/]")

print(f"Decrypted Message as String: [bold purple]{num_to_str(decrypted)}[/]")
