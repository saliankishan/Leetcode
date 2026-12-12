class Solution:
    def romanToInt(self, s: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
                  'C': 100, 'D': 500, 'M': 1000}
        total = 0
        right = 0

        for symbol in reversed(s):
            value = values[symbol]
            total += -value if value < right else value
            right = value

        return total
        