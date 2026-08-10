class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        net_sum = 0
        def backtrack(index , curr_state: int):
            if index == len(nums):
                return curr_state
            include_curr = backtrack(index+1, curr_state^nums[index])
            exclude_curr = backtrack(index+1, curr_state)

            return exclude_curr + include_curr
        
        return backtrack(0,0)

            

        


        