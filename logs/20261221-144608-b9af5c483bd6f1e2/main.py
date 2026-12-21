import math
n=int(input())
dem
for i in (1,n+1):
  
  for j in range(2,int(math.sqrt(i)+1)):
    if i%j==0 and n%i==0:
       dem+=1
  print(dem)      
  
  