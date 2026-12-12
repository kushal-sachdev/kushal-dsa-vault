class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        best = 0
        for s in sentences:
            count = len(s.split())
            if count > best:
                best = count
        return best