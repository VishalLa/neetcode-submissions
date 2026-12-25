class Solution:
    # with division
    # def productExceptSelf(self, nums: List[int]) -> List[int]:
    #     import math
    #     total_prod: int = math.prod(nums)
    #     product_arr: List[int] = []
    #     for num in nums:
    #         if num != 0:
    #             product_arr.append(total_prod // num)
    #         else:
    #             copy_arr = nums.copy()
    #             copy_arr.remove(num)
    #             product_arr.append(math.prod(copy_arr))
    #     return product_arr

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out: List[int] = [1] * n

        # prefix: product of every thing upto left
        prefix = 1
        for i in range(n):
            out[i] = prefix
            prefix *= nums[i]
        
        # suffix: product for every thing upto right
        suffix = 1
        for i in range(n - 1, -1, -1):
            out[i] *= suffix
            suffix *= nums[i]
        
        return out
        