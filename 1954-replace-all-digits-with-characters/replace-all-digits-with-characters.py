class Solution:
    def replaceDigits(self, s: str) -> str:
        arr=list(s)
        for i in range(1,len(arr),2):
            previous_character=arr[i-1]
            digit=ord(arr[i])-ord('0')
            arr[i]=chr(ord(previous_character)+digit)
        return"".join(arr)    