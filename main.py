#imports
import pygame, sys, math, time
from PieceClasses.pawn import Pawn
from allocateID import SetId
pygame.init()
#display
SW = 1000
SH = 1000
clock = pygame.time.Clock()
display = pygame.display.set_mode((SW, SH))
oldchessboard = pygame.image.load('assets/gameboard.png')
chessboard = pygame.transform.scale(oldchessboard, (1000, 1000))
def ImgSetup(path):
    oldimg = pygame.image.load(path)
    img = pygame.transform.scale(oldimg, (100, 100))
    return img
#placesdic
Places = {
    
}
#load imgs into memory
WPawn = ImgSetup('Pieces/white/whitepawn.png')
BPawn = ImgSetup('Pieces/black/blackpawn.png')
WRook = ImgSetup('Pieces/white/whiterook.png')
BRook = ImgSetup('Pieces/black/blackrook.png')
WKnight = ImgSetup('Pieces/white/whiteknight.png')
BKnight = ImgSetup('Pieces/black/blackknight.png')
WBishop = ImgSetup('Pieces/white/whitebishop.png')
BBishop = ImgSetup('Pieces/black/blackbishop.png')
WQueen = ImgSetup('Pieces/white/whitequeen.png')
BQueen = ImgSetup('Pieces/black/blackqueen.png')
WKing = ImgSetup('Pieces/white/whiteking.png')
BKing = ImgSetup('Pieces/black/blackking.png')
#gamelogic
chess_board = [
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None],
]
for board_x in range(8):
    for board_y in range(8):
        square_y = 13 + (125 * board_y)
        square_x = 13 + (125 * board_x)
        chess_board[board_y][board_x] = (square_x, square_y)
#make pieces out of classes
wpawn1 = Pawn()
wpawn1.color = "w"
wpawn1.pos = chess_board[1][1]
wpawn1.id = SetId(wpawn1.color, wpawn1.moves, wpawn1.pos)
print(wpawn1.id)
#game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            running = False
    display.blit(chessboard)
    display.blit(WPawn, chess_board[1][1])
    clock.tick(60)
    pygame.display.flip()