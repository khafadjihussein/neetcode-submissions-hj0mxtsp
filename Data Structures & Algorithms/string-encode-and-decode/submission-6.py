class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in strs:
            x = str(len(i)) + '#' + str(i)
            s += x
        return s

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded = defaultdict(str)
        while i < len(s):
            word_length = 0
            word = ''
            while s[i].isdigit():
                word_length = word_length*10 + int(s[i])
                i += 1
            if i == '#':
                word = ''.join(s[i+1:word_length + i + 1])
                decoded.append(word)
                i = word_length + i + 1
        return decoded




