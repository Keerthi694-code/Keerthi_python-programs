# counter = 0
# def fib(n):
#     global counter
#     counter+=1
#     if n==0 or n==1:
#         return n
#     return fib(n-1)+fib(n-2)

# n =3
# print("\nfib of 3:", fib(n))
# print(counter) 

# counter =0
# memo = [None] * 100
# def fib(n):
#     global counter
#     counter+=1
#     if memo[n] is not None:
#         return memo[n]
#     if n ==0 or n==1:
#         return n    
#         memo[n] = fib(n-1)+fib(n-2)

# n =99
# print("\nfib of 99:", fib(n))
# print(counter)

ip = input("enter ip address:")
pa = ip.split(".")
if pa !=4:
    print("not valid")
else:
    print("valid")

for i in pa:
    if not i.isdigit():
        print("not valid")
    else:
        print("valid")
        n = int(i)
    if n <0 or n>255:
        print("invalid")
    else:
        print("valid")
        f = int(pa[0])
    if  1<= f <=126:
        print("valid")
        print("class A")
    else:
        if 128<=f<=191:
            print("valid")
            print("class B")



