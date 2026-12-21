class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_prod = 1
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                total_prod *= num

        if zero_count > 1:
            return [0] * len(nums)

        prods = []
        for num in nums:
            if zero_count == 1:
                prods.append(total_prod if num == 0 else 0)
            else:
                prods.append(total_prod // num)
            
        return prods
