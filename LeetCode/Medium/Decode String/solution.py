class Solution:
    def decodeString(self, s: str) -> str:
        self.i = 0
        def parse():
            res = []
            num = 0
            while self.i < len(s):
                c = s[self.i]
                self.i += 1
                if c.isdigit():
                    num = num * 10 + int(c)
                elif c == '[':
                    res.append(parse() * num)
                    num = 0
                elif c == ']':
                    return ''.join(res)
                else:
                    res.append(c)
            return ''.join(res)
        return parse()
