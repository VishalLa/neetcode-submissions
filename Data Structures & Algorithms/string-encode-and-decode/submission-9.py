class Solution:

    CHAR = "abcdefghijklmnopqrstuvwxyz"
    UPPER_CHAR = list(CHAR.upper())
    SMALL_CHAR = list(CHAR)

    def _hash(self, s: str) -> str:
        s_len = len(s)
        hashed_str: str = "" 

        for ch in s:
            if ch.isupper():
                idx = self.UPPER_CHAR.index(ch)
                hashed_ch = self.UPPER_CHAR[(idx + s_len) % 26]
            elif ch.islower():
                idx = self.SMALL_CHAR.index(ch)
                hashed_ch = self.SMALL_CHAR[(idx + s_len) % 26]
            else:
                # replace space with #
                hashed_ch = ch
            hashed_str += hashed_ch
        
        return hashed_str

    def _rehash(self, s: str) -> str:
        s_len = len(s)
        original_str: str = "" 

        for ch in s:
            if ch.isupper():
                idx = self.UPPER_CHAR.index(ch)
                original_ch = self.UPPER_CHAR[(idx - s_len) % 26]
            elif ch.islower():
                idx = self.SMALL_CHAR.index(ch)
                original_ch = self.SMALL_CHAR[(idx - s_len) % 26]
            else:
                original_ch = ch
            original_str += original_ch
        
        return original_str


    def encode(self, strs: List[str]) -> str:
        hashed_strings = ""
        for chs in strs:
            hashed = self._hash(chs)
            hashed_strings += f"{len(hashed)}#{hashed}"
        print(hashed_strings)
        return hashed_strings

    def decode(self, s: str) -> List[str]:
        rehashed_strs: List[str] = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            word = s[j + 1 : j + 1 + length]
            rehashed_strs.append(self._rehash(word))
            i = j + 1 + length
        return rehashed_strs
