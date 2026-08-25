class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        a = []
        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:  # skip duplicate n1
                continue

            n1 = nums[i]
            target = -n1
            j, k = i+1, len(nums)-1

            while j < k:
                s = nums[j] + nums[k]

                if s == target:
                    a.append([n1, nums[j], nums[k]])
                    j += 1
                    k -= 1
                    # skip duplicates safely
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
                elif s < target:
                    j += 1
                else:
                    k -= 1

        return a
