class Solution:
    def secondHighest(self, s: str) -> int:
        # a=[]
        # for i in s:
        #     if i.isdigit():
        #         a.append(int(i))
        
        # a.sort()
        # return a[-2] if len(a) >= 2 else -1
        digits = sorted({int(ch) for ch in s if ch.isdigit()})
        return digits[-2] if len(digits) >= 2 else -1
