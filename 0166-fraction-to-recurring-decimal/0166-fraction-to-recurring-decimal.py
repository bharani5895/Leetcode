class Solution:
    def fractionToDecimal(self, n: int, d: int) -> str:
        if n == 0:
            return "0"
        
        res = []
        if (n < 0) ^ (d < 0):
            res.append("-")
            
        a, b = abs(n), abs(d)
        res.append(str(a // b))
        rem = a % b
        
        if rem == 0:
            return "".join(res)
            
        res.append(".")
        rem_map = {}
        
        while rem != 0:
            if rem in rem_map:
                pos = rem_map[rem]
                res.insert(pos, "(")
                res.append(")")
                break
                
            rem_map[rem] = len(res)
            res.append(str(rem * 10 // b))
            rem = (rem * 10) % b
            
        return "".join(res)