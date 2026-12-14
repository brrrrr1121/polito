from time import time

def somma_divisori(n):
    somma=0
    for i in range(1,n):
        if n%i==0:
            somma+=i
    return somma

def e_perfetto(n):
    return n == somma_divisori(n)

n=int(input("Inserisi il n:"))
time_i=time()
print("I numeri perfetti sono:", end=" ")
for i in range(1,n+1):
    if e_perfetto(i):
        print(i,end=" ")

tempo=time()-time_i
print(f"Tempo:{tempo:.5f}secondi")