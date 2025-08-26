from operator import truediv

n0 = 0
n1 = 1

for f in range(51):
    print(n0)

    fn = n0 + n1
    n0 = n1
    n1 = fn
