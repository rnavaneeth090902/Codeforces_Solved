n,t = input().split()
n,t = int(n), int(t)

s=input()

queue = list(s)

for i in range(0,t,1):
    j=0
    while (j<n-1):
        if queue[j]=='B' and queue[j+1]=='G': 
            temp = queue[j+1]
            queue[j+1] = queue[j]
            queue[j] = temp
            j=j+2
        else:
            j=j+1

print(''.join(queue)) 