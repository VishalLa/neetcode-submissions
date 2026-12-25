class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        import math
        total_prod: int = math.prod(nums)
        product_arr: List[int] = []
        for num in nums:
            if num != 0:
                product_arr.append(int(total_prod / num))
            else:
                copy_arr = nums.copy()
                copy_arr.remove(num)
                product_arr.append(math.prod(copy_arr))
        return product_arr
        