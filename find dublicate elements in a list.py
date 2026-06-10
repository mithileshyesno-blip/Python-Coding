# l = [1, 2, 3, 4, 2]
# l.sort()
# for i in range(len(l)-1):
#     if l[i] == l[i+1]:
#         print(l[i])


l = [1, 2, 3, 4, 2,5]

d = []

for i in l:
    if i not in d:
        d.append(i)
    else:
        print(i) 

