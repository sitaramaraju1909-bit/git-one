n = int(input("enter a value"))
sum = 0
for i in range(1,n+1):
    b = len(str(i))
    sum = i**b
if sum == n:
        print(n)
#badrinath
n = int(input("enter Pin "))
i = 3
while i == 0:
    if str(n) == "484484":
        print("Incorrect pin")
        i -= 1
    else:
        print("Welcome")
        break
if i == 0:
    print("try later")