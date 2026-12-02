from day_base import Day


class Day2(Day):

    def __init__(self):
        super().__init__(2026, 2, 'Fulminating Farmland', expected_a=16, expected_b=32, debug=False)
        
    def part_a(self):
        distance = self.calculate_distance(self.input[0])

        return distance

    def part_b(self):
        best_order = 'rvbgyo'
        sorted_instruction = list(sorted(self.input[0], key=lambda x: best_order.index(x)))
        return self.calculate_distance(sorted_instruction)

    def calculate_distance(self, instructions: list[str]):
            distance_from_point_to_point = self.distance_map()
    
            distance = 0
            current_waypoint = 'r'
            for next_waypoint in instructions:
                distance += distance_from_point_to_point[(current_waypoint, next_waypoint)]
                current_waypoint = next_waypoint
            return distance

    def distance_map(self):
        waypoint_order = 'roygbv'
        distance_from_point_to_point: dict[tuple[str, str], int] = dict()
        for i, v1 in enumerate(waypoint_order):
            for j, v2 in enumerate(waypoint_order):
                if v1 != v2:
                    distance_from_point_to_point[(v1, v2)] = (j - i) % len(waypoint_order)
                else:
                    distance_from_point_to_point[(v1, v2)] = len(waypoint_order)
        return distance_from_point_to_point



if __name__ == '__main__':
    (Day2()).run()

