class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasset = set(nums)
        if (len(hasset) == len(nums)):
            return False
        else:
            return True
    
            
        


