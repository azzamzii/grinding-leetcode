'''
Big O/ Time complexity: O(n) due to using loop, actualy it is O(1.5n) because there are 2 loop
Space complexity: k for valid_s
'''

class Solution:
    def isPalindrome(self, s: str) -> bool:
        #Loop through the string s, if checked is not in the valid ch, don't assign into valid_s
        valid_s=[]
        for ch in s:
            if ch.isalnum():
                valid_ch = ch.casefold()
                valid_s.append(valid_ch)
        
        #Loop through valid_s, compare the first with the end, the loop only need to be half not full
        for i in range(len(valid_s)//2):
            #if it is not the same return false
            if valid_s[i] != valid_s[len(valid_s)-1-i]:
                return False
        
        #return true
        return True