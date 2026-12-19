A, B = map(int, input().split())
C = int(input())

B = B + C

if B>60:
    A = A + (B//60)
    B = B % 60

elif B==60:
    A=A+1
    B=0

if A >= 24:
    A = A % 24

print(A, B)