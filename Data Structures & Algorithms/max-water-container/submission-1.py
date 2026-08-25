class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j=len(heights)-1
        A1=0
        while i<j:
            A=min(heights[i],heights[j])*(j-i)
            A1=max(A,A1)
            if i<j and heights[i]<heights[j]:
                i+=1
            else :
                j-=1
        return A1


            