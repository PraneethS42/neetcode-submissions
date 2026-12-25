class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reachable = [False] * len(nums)
        reachable[0] = True
        for i in range(len(nums)):
            if reachable[i] == True: # this can be reached from previous
                for j in range(i+1, i+1+nums[i]):
                    if j >= len(nums):
                        continue
                    reachable[j] = True

        print(reachable)
        return reachable[-1]
        