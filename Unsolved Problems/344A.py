#Didn't read the question properly,  after youtuber explanation of question. Understood the problem
n = int(input())

count = 1
temp = ""
for i in range(0,n,1):
    magent = input()
    if(i==0):
        temp=magent
    else:
        if(magent!=temp):
            count+=1
        temp=magent

print(count)