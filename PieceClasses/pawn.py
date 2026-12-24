import pygame
class Pawn:
    def __init__(self):
        self.color = None
        self.img = None
        self.id = None
        self.moves = 0
        self.pos = None
    def MovePiece(desiredplace):
        return display.blit(WPawn,  desiredplace)