from collections import deque

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        d = deque()

        for element in tokens:
            if element == "+" or element == "-" or element == "*" or element == "/":
                num = d.pop()
                if element == "+":
                    d[-1] += num
                elif element == "-":
                    d[-1] -= num
                elif element == "*":
                    d[-1] *= num
                else:
                    d[-1] = int(d[-1] / num)
            else:
                d.append(int(element))

        return d[0]