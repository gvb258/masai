'''a=10
b=20
c=0
c=a
a=b
b=c
print(a)
print(b)
'''




total = 0
for i in range(1, 8):
    print(i % 3,i)
    if i % 3 == 0:
        continue
    if i==6:
        break
    total += i
print(total)