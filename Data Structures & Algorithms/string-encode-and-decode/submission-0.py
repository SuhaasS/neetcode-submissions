class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            n = len(s)
            if n < 10:
                n = f"00{n}"
            elif n < 100:
                n = f"0{n}"

            output += f"{n}{s}"
        
        return output

    def decode(self, s: str) -> List[str]:
        output = []

        n = len(s)
        i = 0
        while i < n:
            local_n = int(s[i : i+3])
            output.append(s[i+3 : i + 3 + local_n])
            i = i + 3 + local_n
        
        return output

