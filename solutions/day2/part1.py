from solutions.common.load_lines import load_lines


def main():
    line = load_lines(2)[0]
    waypoints = 'roygbv'

    current_index = 0
    total = 0
    for next_position in line:
        next_index = waypoints.index(next_position)
        diff = next_index - current_index
        total += diff
        if diff <= 0:
            total += len(waypoints)
        
        current_index = next_index
    
    print(total)