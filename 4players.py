import math
import matplotlib.pyplot as plt

def main(divisions: int) -> tuple[list[float], list]:
    def space_calc(n1: int, n2: int, n3: int, target: int) -> float: # Returns space of target when given all 4
        n1, n2, n3 = sorted([n1,n2,n3])
        if target < n1:
            return target + (n1 - target) / 2
        elif target < n2:
            return (n2 - n1) / 2
        elif target < n3:
            return (n3 - n2) / 2
        else:
            return (target - n3) / 2 + (divisions - target)
        
    def person2(p1: int) -> list[int]:
        trend2 = []
        for p2 in range(divisions + 1):
            if p1 == p2:
                trend2.append(0)
                continue
            p3 = person3(p1,p2)
            total = 0
            for pos3 in p3:
                subtotal = 0
                p4 = person4(p1,p2,pos3)
                for pos4 in p4:
                    subtotal += space_calc(p1, pos3, pos4, p2)
                total += subtotal / len(p4)
            space = total / len(p3)
            trend2.append(space)
        highest = max(trend2)
        return [i for i, x in enumerate(trend2) if x == highest]
                
        
    def person3(p1: int, p2: int) -> list[int]: # Returns best possible position(s) for p2 when given p1
        trend3 = []
        for p3 in range(divisions + 1):
            if p1 == p3 or p2 == p3: # Cannot be in the same position to make calculations easier.
                trend3.append(0)
                continue
            p4 = person4(p1, p2, p3)
            total = 0
            for pos4 in p4:
                total += space_calc(p1, p2, pos4, p3) # Only pos4 is playing optimally here p3 has no control over p1 or p2
            space = round(total / len(p4), 10) # Must round before making comparison for which is max space later
            trend3.append(space)
        highest = max(trend3)
        return [i for i, x in enumerate(trend3) if x == highest]

    def person4(p1: int, p2: int, p3: int) -> list[int]: # Returns best possible position(s) for p4 when given p1, p2, p3
        p1, p2, p3 = sorted([p1, p2, p3])
        left = p1 - 0.5
        midleft = (p2 - p1) / 2
        midright = (p3 - p2) / 2
        right = divisions - p3 - 0.5
        m = max(left, midleft, midright, right)
        best = []
        if math.isclose(m, left):
            best.append(p1-1)
        if math.isclose(m, midleft):
            best.append(int((p2+p1)/2))
        if math.isclose(m, midright):
            best.append(int((p2+p3)/2))
        if math.isclose(m, right):
            best.append(p3+1)
        return best
    
    trend = []
    data = []
    for p1 in range(divisions + 1):
        p2 = person2(p1)
        total2 = 0
        for pos2 in p2:
            p3 = person3(p1, pos2)
            total3 = 0
            for pos3 in p3:
                p4 = person4(p1, pos2, pos3)
                total4 = 0
                for pos4 in p4:
                    space = space_calc(p1, pos2, pos3, pos4)
                    total4 += space
                    data.append([p1,pos2,pos3,pos4,space])
                total3 += total4 / len(p4)
            total2 += total3 / len(p3)
        trend.append(total2/(len(p2)*divisions))
    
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
    print(main(200))