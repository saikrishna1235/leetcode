class Solution:
    def nextPermutation(self, arr: list[int]) -> None:
        pos = len(arr) - 2
        while pos >= 0 and arr[pos] >= arr[pos + 1]:
            pos -= 1
        if pos >= 0:
            nxt = len(arr) - 1
            while arr[nxt] <= arr[pos]:
                nxt -= 1
            arr[pos], arr[nxt] = arr[nxt], arr[pos]
        arr[pos + 1:] = reversed(arr[pos + 1:])
