#8:05pm Part 1. Finished 8:30
#Idea: Turn map to 2d Array:
#To check for square: for each tree, and for each tree to its right, take distance
# between them d. Look for trees at index j+d for each of the trees. If there is
#then square. otherwise no square. Loop
# 11:23 am Part 2 Finished 1:00pm ->... yeah we dont talk about it
#Idea : put location of each tree on another array ( early optimization). Each
#tree looks down the array , finds its delta with that tree ( moves right or left and moves down)
#Observation: for a square to exist. the other 3 trees follow a pattern there are two options
#2nd Tree is to the Right of Tree1 var C = +1
#2nd Tree is to the left. var C = -1
# Algo :
#    x = distance from tree 1 to tree2 abs( tree2col -tree1col)
#    c1 if x>0, c2 if x<0. no x = 0 possible ( trees overlap)
#   y = tree2row - tree1row
#   Tree 3 must be at  (tree2col-c(y) , tree2row+(x))
# tree 4 must be at ( tree3col-c(x),tree3row -(y))

file = "input/i_d3.txt"
with open(file) as f:
    cols = 0
    rows= 0
    for line in f:
        if rows ==0:
            for el in line.strip():
                cols+=1
        rows+=1
    forest = [[0 for _ in range(cols)] for _ in range(rows)]

trees = []
with open(file) as f:
    for i,line in enumerate(f):
        for j,el in enumerate(line.strip()):
            forest[i][j] = el
            if el == "#": #for part 2:
                trees.append([i,j])


def search_square(row1, column1, column2):
    distance = column2-column1
    if distance >= rows-row1:
        return False
    return forest[row1+distance][column1]== "#" and forest[row1+distance][column2]=="#"

def search_square_2(row1, row2 , column1, column2):

    # FIX: only build the square from the edge that goes to the right of tree 1.
    # tree 1 is the square's first corner (top, then left), so exactly one of its
    # two neighbours has column2 > column1 -> every square is counted exactly once.
    # (tilted squares used to be counted twice, 45 degree ones zero times)
    if column2 <= column1:
        return False

    c = 1
    if column2-column1<0:
        c =-1
    x = abs(column2-column1)
    y = abs(row2-row1)
    t3_row = row2+x
    t3_col = column2 - c * y
    if t3_row >=rows or t3_row<0 or t3_col<0 or t3_col>=cols:
        return False
    tree3_candidate = forest[t3_row][t3_col]
    if tree3_candidate !="#":
        return False

    t4_row =t3_row -y
    t4_col = t3_col - c * x
    if t4_row >= rows or t4_row <0 or t4_col >= cols or t4_col<0:
        return False
    # FIX: removed the "t4_row == row2 -> return False" edge case.
    # it only triggered on 45 degree edges and threw those squares away entirely
    tree4_candidate = forest[t4_row][t4_col]
    if tree4_candidate  == "#":
        print(f"t3({t3_row},{t3_col}). t4({t4_row},{t4_col})")
        return True

    return False

# 2nd Tree is to the Right of Tree1 var C = +1
# 2nd Tree is to the left. var C = -1
# Algo :
#    x = distance from tree 1 to tree2 abs( tree2col -tree1col)
#    c1 if x>0, c2 if x<0. no x = 0 possible ( trees overlap)
#   y = tree2row - tree1row
#   Tree 3 must be at  (tree2col-c(y) , tree2row+(x))
# tree 4 must be at ( tree3col-c(x),tree3row -(y))


squares = 0
for i,row in enumerate(forest):
    for j,spot in enumerate(row):
        if spot == "#":
            # print("found spot",i,j)
            # PART 1
            # for k in range(j+1,len(row)):
            #     if forest[i][k] == "#": #found another tree to the right of first tree
            #         if search_square(row1 = i,column1 = j, column2 = k):
            #             print(i,j,k)
            #             squares+=1
            # PART 2
            for tree in trees:
                if (tree[0] == i and tree[1]> j) or tree[0]>i:
                    print(f"Potential squares {i,j}, and {tree[0]},{tree[1]}")
                    if search_square_2(row1 = i, row2 = tree[0],column1 = j, column2 = tree[1]):
                        print("found square")
                        squares+=1
            trees.remove([i,j])
            forest[i][j]="."
print(f"squares:{squares}")