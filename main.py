import os
import sys
import random
import pygame as pg

from loadingWords import *
from csp import *
from solver import *

# CONFIG for pygame
WIDTH, HEIGHT   = 460, 660
ROWS, COLS      = 6, 5
TILE_SIZE       = 60
GAP             = 8
MARGIN_TOP      = 110
RADIUS          = 10

BG_COLOR        = (15, 15, 15)
OUTLINE_COLOR   = (55, 55, 55)
COLOR_ABSENT    = (100, 100, 100)
COLOR_PRESENT   = (199, 179, 20)
COLOR_CORRECT   = (26, 163, 89)
TEXT_COLOR      = (255, 255, 255)

SHOW_TARGET     = True
AUTO_DELAY_MS   = 1500
FONT_NAME       = pg.font.match_font("serif")
FONT_SIZE       = 36
##########

def draw_tile(screen, font, r, c, ch, stat):
    grid_w = COLS*TILE_SIZE + (COLS-1)*GAP
    left   = (WIDTH-grid_w)//2
    x = left + c*(TILE_SIZE+GAP)
    y = MARGIN_TOP + r*(TILE_SIZE+GAP)
    rect = pg.Rect(x, y, TILE_SIZE, TILE_SIZE)

    if stat == 'g': fill = COLOR_CORRECT
    elif stat == 'y': fill = COLOR_PRESENT
    elif stat == 'b' and ch: fill = COLOR_ABSENT
    else: fill = BG_COLOR

    pg.draw.rect(screen, fill, rect, border_radius=RADIUS)
    pg.draw.rect(screen, OUTLINE_COLOR, rect, 2, border_radius=RADIUS)

    if ch:
        surf = font.render(ch.upper(), True, TEXT_COLOR)
        screen.blit(surf, surf.get_rect(center=rect.center))


def draw_board(screen, font, state):
    for r in range(ROWS):
        for c in range(COLS):
            ch, st = None, ''
            if r < len(state['guesses']):
                ch = state['guesses'][r][c]
                st = state['feedback'][r][c]
            draw_tile(screen, font, r, c, ch, st)


def draw_banner(screen, font, state):
    if SHOW_TARGET:
        tgt = font.render(f"TARGET: {state['target'].upper()}", True, TEXT_COLOR)
        screen.blit(tgt, (WIDTH//2 - tgt.get_width()//2, 30))

    # final message on last row
    if len(state['guesses']) >= ROWS or (state['feedback'] and state['feedback'][-1] == ['g']*COLS):
        msg = 'YOU WIN!' if (state['feedback'] and state['feedback'][-1] == ['g']*COLS) else f"WORD WAS {state['target'].upper()}"
        surf = font.render(msg, True, TEXT_COLOR)
        screen.blit(surf, surf.get_rect(midtop=(WIDTH//2, 60)))


def main():
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Wordle Solver")
    clock = pg.time.Clock()
    font = pg.font.SysFont(FONT_NAME, FONT_SIZE, bold=True)

    # Load data
    guess_list = load_words()
    sol_list   = load_solutions()

    while True:
        # first pick a new target from solutions / sol_list
        target = random.choice(sol_list)
        print(f"[DEBUG] target word: {target}")

        #get the guesses
        guesses = solve_one(target, guess_list)

        #animating each guesses
        state = {'target': target, 'guesses': [], 'feedback': []}
        for g in guesses:
            fb = evaluate_guess(target, g)
            state['guesses'].append(g)
            state['feedback'].append(fb)
            screen.fill(BG_COLOR)
            draw_banner(screen, font, state)
            draw_board(screen, font, state)
            pg.display.flip()
            pg.time.wait(750)

        #pause before new round
        pg.time.wait(AUTO_DELAY_MS)

        #press esc for quiting
        for e in pg.event.get():
            if e.type == pg.QUIT or (e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE):
                pg.quit(); sys.exit()

        clock.tick(60)


main()
