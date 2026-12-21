import math
n=int(input())
dem=0
for i in (2,n+1):
    if  n%i==0 :
        for j in range(2,int(math.sqrt(i)+1)):
         if  n%i==0 and i%j==0:
          dem+=1
print(dem)      
  
  