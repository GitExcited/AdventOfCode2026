# Puzzel 6 start at 1:21
# Idea: Turn input into graph
# Function 1 finds shortest path between two points using BFS ( returns the path )
# Attribute Corner: a number is a corner if its connectd to only 2 other elements
# Corners need to be tracked using some loop ovr Node. A node knows its neighbours and number
# Find shortest path between any two corners, thats squre length
# Find middle element between two corner ( using shortest path)
# using all 4 middle elements btween all corners:
# Funciton 2: find all elements that can be travaled with 4 steps ( BFS again)
# Finally, the only overlapping element from performing function2 on each middle element is the middle of square


with open("input/d_6.txt") as f:
