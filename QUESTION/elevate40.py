"2206. Divide Array Into Equal Pairs"

l = [2,2,2,3,3,2,2]
d={}
for i in l:
    if i not in d:
        d[i] = 1
    else:
        d[i] += 1
print(d)

for i in d.values():
    if i % 2 != 0:
        print(" do not make pairs ...")
        break
    else:
        print("make pair")



"2341. Maximum Number of Pairs in Array"

l = [2,2,2,3,3,2,2]
d = {}
s = 0
for i in l:
    if i not in d:
        d[i] = 1
    else:
        d[i] += 1
print(d)
for i in d.values():
    c = i // 2
    s += c
print(s)


"""2357 . make array zero by subtracting equal amount"""







