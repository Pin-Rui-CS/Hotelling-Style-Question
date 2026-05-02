"""
This code is attempting to simulate the following game.
Three players will place their markers sequentially on a line from 0 to 1.
Each player owns the portion of the line that is closest to their marker.
All players are rational.
Where does player 1 place his marker such that he guarantees himself the 
highest possible payoff after players 2 and 3 have played?
"""
import math
import matplotlib.pyplot as plt

def main(divisions: int) -> tuple[list[float], list]:
    def space_calc(n1: int, n2: int, target: int) -> float: # Returns space of target when given all 3
        n1, n2 = sorted([n1,n2])
        if target < n1:
            return target + (n1 - target) / 2
        elif target < n2:
            return (n2 - target) / 2 + (target - n1) / 2
        else:
            return (target - n2) / 2 + (divisions - target)

    def person2(p1: int) -> list[int]: # Returns best possible position(s) for p2 when given p1
        trend2 = []
        for p2 in range(divisions + 1):
            if p1 == p2: # Cannot be in the same position to make calculations easier.
                trend2.append(0)
                continue
            p3 = person3(p1, p2)
            total = 0
            for pos3 in p3:
                total += space_calc(p1, pos3, p2) # Only pos3 is playing optimally here p2 has no control over p1
            space = round(total / len(p3), 10) # Must round before making comparison for which is max space later
            trend2.append(space)
        highest = max(trend2)
        return [i for i, x in enumerate(trend2) if x == highest]

    def person3(p1: int, p2: int) -> list[int]: # Returns best possible position(s) for p3 when given p1 and p2
        p1, p2 = sorted([p1, p2])
        left, right = p1 - 0.5, divisions - p2 - 0.5
        middle = (p2 - p1) / 2
        m = max(left, middle, right)
        best = []
        if math.isclose(m, left):
            best.append(p1-1)
        if math.isclose(m, middle):
            best.append(int((p2+p1)/2)) # Technically p3 can put anywhere in the middle and will have the same space. But I assume he is a fair person.
        if math.isclose(m, right):
            best.append(p2+1)
        return best
    
    trend = []
    data = []
    for p1 in range(divisions + 1):
        p2 = person2(p1)
        total2 = 0
        for pos2 in p2: # Max a couple of options
            p3 = person3(p1, pos2)
            total3 = 0
            for pos3 in p3:
                space = space_calc(pos2, pos3, p1)
                total3 += space/divisions
                data.append([p1,pos2,pos3,space])
            total2 += total3/len(p3)
        trend.append(total2/len(p2))
    
    x = [i/divisions for i in range(divisions + 1)]
    y = trend

    # Create the plot
    plt.plot(x, y)

    # Add titles and labels
    plt.title("Hotelling Style Question")
    plt.xlabel("Positions for Player 1")
    plt.ylabel("Space Obtained")

    # Display the graph
    plt.show()
    return trend, data

if __name__ == "__main__":
    print(main(1000))