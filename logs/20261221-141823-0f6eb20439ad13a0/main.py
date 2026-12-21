# TODO: Chia hết từng thừa số nguyên tố, cập nhật thừa số lớn nhất.
# TODO: Kiểm tra phần còn lại sau vòng lặp và in đáp án.
import math
n=int(input())
max=[]
for i in range(2,n+1):
  if n%i==0:
   return  i
     for j in range(2,int(math.sqrt(i))+1):
       if i%j!=0:
         return  max==i
print(max)      
    
      
  