def rearrange_by_frequency(nums: list[int]) -> list[int]:
   count = {}
   for n in nums:
        if n in count:
            count[n] += 1
        else:
            count[n] = 1
   m=sorted(count, key=lambda x: (-count[x], x))
   n=[]
   for i in m:
       n+=[i]*count[i]
   return n    




print(rearrange_by_frequency([4, 5, 6, 5, 4, 3, 4]))
# Kutilgan natija: [4, 4, 4, 5, 5, 3, 6]