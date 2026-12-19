A, B, C = map(int, input().split())
i=int
if A==B==C:
    i=10000+A*1000
elif A==B:
    i=1000+A*100
elif A==C:
    i=1000+A*100
elif B==C:
    i=1000+B*100
else:
    i=(max(A, B, C))*100

print(i)