import math
n=int(input())

for i in (3,n+1):
  dem=0
  for j in range(2,int(math.sqrt(i)+1)):
    if i%j==0 and n%i==0:
       dem+=1
  print(dem)      
  
  