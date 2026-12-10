# grid =[ ( ['.']*8)[:] for i in range(8)]
# print(grid)

# # W - WHITE PALYER   B - BLACK PLAYER
# # R - ROOK , H - KNIGHT , B - BISHOP , K - KING , Q - QUEEN

    
# def init_grid():
#     global grid
#     arr = ['R','H','B','K','Q','B','H','R']


#     for x in range(8):
#         grid[0][x]= 'B'+ arr[x]


#     for x in range(8):
#         grid[-1][x]= 'W'+ arr[x] 

#     for x in range(8):
#         grid[1][x] = "BP"    

#     for x in range(8):
#         grid[-2][x] = "WP"

# turn = 0



# def print_grid():
#     global grid
#     for x in grid:
#         print(x)
        

# def movable(x,y,ex,ey):
#     return True


# def validate_move(x,y,ex,ey):
#     global turn , grid
#     coin = grid [x][y]
#     end_coin = grid [ex][ey]
#     if (turn == 1 and (coin[0]== 'B' or end_coin[0]== 'W' )) or (turn== 0 and (coin[0]== 'W' or (end_coin[0]== 'B'))):
#         return False
#     else:
#         res = movable(x,y,ex,ey)
#         if res is True:
#             grid[ex][ey]= coin
#             grid[x][y]='.'
#         else:
#             print("Invalid Move ...given Unreachable")  




        
      
        
        
        

# def move():
#     global turn
#     if (turn == 1):
#         print("white's move")
#         x,y = map(int,input("enter start points: ").split(' '))
#         ex,ey = map(int,input("enter end points: ").split(' '))
#         res = validate_move(x,y,ex,ey)
#         turn=0
#     else:
#         print("Black's move")
#         x,y = map(int,input("enter start points: ").split(' '))
#         ex,ey = map(int,input("enter end points: ").split(' '))
#         res = validate_move(x,y,ex,ey)
#         turn=1
        
        
        
# init_grid()        
# while(True):
#     move()
#     print_grid()
    
    
    

     

  





grid = [['.'] * 8 for i in range(8)]

# W - WHITE PLAYER, B - BLACK PLAYER
# R - ROOK, H - KNIGHT, B - BISHOP, K - KING, Q - QUEEN

def init_grid():
    global grid

    arr = ['R', 'H', 'B', 'K', 'Q', 'B', 'H', 'R']

    for x in range(8):
        grid[0][x] = 'B' + arr[x]
        grid[7][x] = 'W' + arr[x]
        grid[1][x] = 'BP'
        grid[6][x] = 'WP'


turn = 0   # 0 = White, 1 = Black


def print_grid():
    for row in grid:
        print(row)


def movable(x, y, ex, ey):
    return True


def validate_move(x, y, ex, ey):
    global grid, turn

    # Check board boundaries
    if not all(0 <= n < 8 for n in [x, y, ex, ey]):
        print("Invalid position")
        return False

    coin = grid[x][y]
    end_coin = grid[ex][ey]

    # Check empty starting position
    if coin == '.':
        print("No coin at starting position")
        return False

    # Check player's coin
    if turn == 0 and coin[0] != 'W':
        print("White can move only White coins")
        return False

    if turn == 1 and coin[0] != 'B':
        print("Black can move only Black coins")
        return False

    # Prevent capturing own coin
    if end_coin != '.' and coin[0] == end_coin[0]:
        print("Cannot capture your own coin")
        return False

    if movable(x, y, ex, ey):
        grid[ex][ey] = coin
        grid[x][y] = '.'
        return True

    print("Invalid Move")
    return False


def move():
    global turn

    if turn == 0:
        print("White's move")
    else:
        print("Black's move")

    x, y = map(int, input("Enter Start Point: ").split())
    ex, ey = map(int, input("Enter End Point: ").split())

    res = validate_move(x, y, ex, ey)

    if res:
        turn = 1 - turn


init_grid()

while True:
    move()
    print_grid()


