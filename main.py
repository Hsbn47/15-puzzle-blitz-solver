"""Sliding puzzle solver for 3x3 and 4x4 boards: insertion sort on a ring.

A tour of the blank around a closed ring of cells keeps the cyclic order of
the tiles and turns the ring by one place. A loop through one 2x2 block lets
a tile hop over two others. Those two macros sort the ring, without search.
"""
import os

# The 3x3 set-up is compiled only when a 3x3 board needs it.
SMALL = """
ring = "\\x06\\x03\\x02\\x05\\x04\\x07\\x08\\x09"
tour = "UULDLDRR"
back = "LLURURDD"
# Same macros as below, but the loop sits two places further along the ring:
# two more tours back before it and two tours forward after it.
hop = back * 4 + "ULURDD" + tour * 2
skip = back * 3 + "UULDRD" + tour * 2
if board == [3, 1, 2, 3, 4, 5, 6, 7, 8, 0]:
    tour = hop = skip = ""
# This ring leaves out cell 1: walk the blank until tile 1 is there. The
# digit at the blank's cell is the next cell; a second route frees corner 3.
while board[1] != 1:
    blank = board.index(0)
    cell = int(("0252169478", "0412583496")[board[3] == 1][blank])
    answer += " R DU L"[cell - blank]
    board[blank], board[cell] = board[cell], 0
"""

name = os.listdir("/input")[0]
source = os.open("/input/" + name, os.O_RDONLY)
# board[0] is the size, so cell k is board[k] and wants tile k.
board = [*map(int, os.read(source, 99).split())]
answer = ""
# Cells 12, 11, 7, 8, 4, ... in tour order, the blank's home last; each
# character stands for the cell, and the tile, of that number.
ring = "\x0c\x0b\x07\x08\x04\x03\x02\x01\x05\x06\x0a\x09\x0d\x0e\x0f\x10"
tour = "ULURULLLDRDLDRRR"
# Two tours back, then a loop: a tile hops back over two others.
hop = "LLLURULURRRDLDRDLLLURULURRRDLDRDLURD"
# One tour back, then the opposite loop: a tile hops over the next two.
skip = "LLLURULURRRDLDRDULDR"
if board[0] == 3:
    exec(SMALL)

tiles = list(ring.translate(board))
answer += tour[tiles.index("\0") + 1:]
tiles.remove("\0")
# Bring each tile to the front of the unsorted rest; parity does the last two.
for tile in ring[:-3]:
    gap = tiles.index(tile)
    del tiles[gap]
    answer += tour * (gap + 1) + hop * (gap // 2) + skip * (gap % 2)
    # A skip swaps the first two of the rest.
    tiles.insert(gap % 2, tiles.pop(0))
# Fifteen tours change nothing: dropping them leaves a solved board no moves.
answer = (answer + tour * 2).replace(tour * 15, "")

# 0o1101 is O_WRONLY | O_CREAT | O_TRUNC.
target = os.open("/output/" + name[:-2] + "out", 0o1101)
os.write(target, answer.encode() + b"\n")
os._exit(0)
