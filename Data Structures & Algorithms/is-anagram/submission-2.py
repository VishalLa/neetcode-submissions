class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # length of both string are not same
        if len(s) != len(t):
            return False

        s, t = s.lower(), t.lower()
        s_list, t_list = list(s), list(t)
        # print(f"s: {s_list}")
        # print(f"t: {t_list}")
        s_list = sorted(s_list)
        t_list = sorted(t_list)
        # print(f"s: {s_list}")
        # print(f"t: {t_list}")

        if s_list != t_list:
            return False
        
        return True
