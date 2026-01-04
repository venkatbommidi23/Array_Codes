#https://www.geeksforgeeks.org/problems/second-largest3735/1

class Solution:
    def getSecondLargest(self, arr):
        first=float('-inf')
        second=float('-inf')
        for num in arr:
            if num>first:
                second=first
                first=num
            elif num>second and num <first:
                second=num
        return second if second!=float('-inf') else -1

      # Time=O(n)
      # Space=O(1)

      #if sorting we get O(nlogn)
