class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        consecutive = 0;
        count = 0;
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
                if count > consecutive:
                    consecutive = count
                    
            else:
                count = 0
        return consecutive