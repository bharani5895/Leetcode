class Solution:

  def productExceptSelf(self, nums: list[int]) -> list[int]:
    n = len(nums)
    res = [1] * n

    # Step 1: Calculate prefix products (product of elements to the left of i)
    prefix = 1
    for i in range(n):
      res[i] = prefix
      prefix *= nums[i]

    # Step 2: Multiply by suffix products (product of elements to the right of i)
    suffix = 1
    for i in range(n - 1, -1, -1):
      res[i] *= suffix
      suffix *= nums[i]

    return res 