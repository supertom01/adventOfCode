from day_base import Day
from collections import Counter
import math

class Day1(Day):

    def __init__(self):
        super().__init__(2026, 1, 'Dusty Shed', expected_a=186276, debug=False)
        
    def part_a(self):
        counter = Counter(self.input)
        most_common = [int(v) for (v,_) in counter.most_common(3)]
        return math.prod(most_common)

    def part_b(self):
        counter = Counter(self.input)
        least_common = [int(v) for (v,_) in counter.most_common()[:-4:-1]]
        return math.prod(least_common)

if __name__ == '__main__':
    (Day1()).run()

