class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        stack = []
        gt = {}
        for num in nums2:
            
            while stack and stack[-1] < num:

                index = stack.pop()
                gt[index] = num

            stack.append(num)

        while stack:
            gt[stack.pop()]  = -1

        results = []
        for num in nums1:
            results.append(gt[num])

        return results