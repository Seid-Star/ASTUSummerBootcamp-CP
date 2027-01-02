class Solution:
    def secondHighest(self, s: str) -> int:
        arr=[]
        for i in s:
            if not i.isalpha():
                arr.append(int(i))
        brr=[]
        for i in arr:
            if i not in brr:
                brr.append(i)
        brr.sort()
        if len(brr)==1 or len(brr)==0:
            return -1
        else:
            return brr[-2]        