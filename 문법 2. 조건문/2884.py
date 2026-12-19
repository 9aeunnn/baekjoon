H, M = map(int, input().split())

if M>45:
    print(H, M-45)

elif H==0 and M<45:
    H = 23
    M = M+60
    print(H, M-45)

elif H>0 and M<45:
    H = H-1
    M = M+60
    print(H, M-45)

else:
    M = M - 45
    print(H, M)