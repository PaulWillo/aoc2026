from collections import Counter

counts = Counter()


result = 1
with open('/Users/paul.edwardw/Documents/personal-code/python/aoc-day1/aoc-day1-data.txt', 'r') as file:
    for line in file:
        if line.strip():
            counts[int(line)] += 1
            print(counts)

for number, count in counts.items():
    #I did this with count > 1 at first, however im thick, I then manually counted up, saw 7 was the max and then worked backwards with this loop
    #forgive me god
    if count > 5:
        print(number, "found", count, "times")
        result = result * int(number)
print(result)








