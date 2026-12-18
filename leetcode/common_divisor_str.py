class Solution(object):
    def gcdOfStrings(self, str1, str2):
        if str1==str2:
            return str1
        output=''
        input=''
        input2=''
        best=''
        for i in str2:
            output+=i
            identical=str1[len(output):(len(output)+len(output))]
            if output==identical or len(output)==len(str1):
                if len(str1)%len(output)==0 and len(str2)%len(output)==0:
                    input=''
                    input2=''
                    for k in range(int(len(str1)/len(output))):
                        input+=output
                    for m in range (int(len(str2)/len(output))):
                        input2+=output
                    if input==str1 and input2==str2:
                        best=output        
        return best
    
solution=Solution()
print(solution.gcdOfStrings("TAUXXTAUXXTAUXXTAUXXTAUXX", "TAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXX")) 
print(solution.gcdOfStrings("ABABABAB","ABAB")) 
print(solution.gcdOfStrings("ABCABC","ABC"))
print(solution.gcdOfStrings("LEET","CODE"))  
print(solution.gcdOfStrings("ABABABAB","ABAB"))  
            
            
