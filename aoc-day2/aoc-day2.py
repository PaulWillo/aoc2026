

with open('/Users/paul.edwardw/Documents/personal-code/python/aoc-day2/aoc-day2-data.txt', 'r') as file:

    myDictValue = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}    
    totalDistance = 0
    for line in file:
        line_values = [myDictValue[char] for char in line if char in myDictValue]
        print(line_values)
        for result in line_values:
            totalDistance += result
            
print(totalDistance)

