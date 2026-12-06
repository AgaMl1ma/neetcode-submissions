class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort() # this makes the origina list sorted

        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]: #this lets us actually look at the items in
            #that index
                return True
        else:
            return False