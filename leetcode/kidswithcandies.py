class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        result=[]
        for j in candies:
            for i in range (len(candies)):
                if j+extraCandies<candies[i]:
                    result.append(False)
                    break
            else:
                result.append(True)
        return result
    
    
kids=Solution() 
print(kids.kidsWithCandies([4,2,2,1],2))
print(kids.kidsWithCandies([2,3,5,1,3],3))
                    