class Solution:
    def isValid(self, s: str) -> bool:
        sk=list()
        tp = 0

        sk = []

        for ch in s:
            if ch in '({[':
                sk.append(ch)
            elif ch == ')':
                if sk and sk[-1] == '(':
                    sk.pop()
                else:
                    return False
            elif ch == '}':
                if sk and sk[-1] == '{':
                    sk.pop()
                else:
                    return False
            elif ch == ']':
                if sk and sk[-1] == '[':
                    sk.pop()
                else:
                    return False

        return len(sk) == 0
                
        