# n = 987654321
# n = str(n)
# for i in range(len(str(n))-1,-1,-1):
#     print(n[i])


n = 123456789
if n == 0:
    print("0")
else:
    rev = 0
    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10
    print(rev)

