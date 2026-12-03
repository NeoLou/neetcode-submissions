class Solution:
    def isOpenBracket(self, c):
        if c == '(' or c == '{' or c == '[':
            return True
        return False

    def isMatching(self, c_open, c_close):
        print(c_open, c_close)
        if c_open == '(' and c_close == ')':
            return True
        elif c_open == '{' and c_close == '}':
            return True
        elif c_open == '[' and c_close == ']':
            return True
        return False

    def isValid(self, s: str) -> bool:
        open_brackets_ind = []
        for i in range(0, len(s)):
            if self.isOpenBracket(s[i]):
                open_brackets_ind.append(i)
            else: #closed
                if not open_brackets_ind:
                    return False
                if not self.isMatching(s[open_brackets_ind.pop()], s[i]):
                    return False
        if open_brackets_ind:
            return False
        return True
