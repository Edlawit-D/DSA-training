class Solution(object):
    def mergeAlternately(self, word1, word2):
        wordmerge=''
        if len(word1)>=len(word2):
            for i in range (len(word1)):
                wordmerge+=word1[i]
                if i in range (len(word2)):
                    wordmerge+=word2[i]
        else:
            for i in range(len(word2)):
                if i in range (len(word1)):
                    wordmerge+=word1[i]
                    wordmerge+=word2[i]
                elif i not in range(len(word1)):
                    wordmerge+=word2[i]
        return wordmerge
                        
    
merge=Solution() 
print(merge.mergeAlternately("ab", "pqrs"))