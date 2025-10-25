"""
Tic-Tac-Toe: Alpha-Beta Minimax (X) vs Random (O)
- Cleaned structure with main()
- Organized constants and helpers
- Random move chooses from valid moves only (no while True)
- Auto quits after 200 games (or on user click) and prints results

Author: Your Name
Course: BSSD 3410/5410
"""

import pygame
import sys
import random
from typing import List, Optional, Tuple

# =========================
# Global-like configuration
# =========================
WIDTH, HEIGHT = 480, 540     # extra space at bottom for status
ROWS, COLS = 3, 3
LINE_COLOR = (30, 30, 30)
BG = (235, 235, 235)
X_COLOR = (30, 80, 180)
O_COLOR = (200, 60, 60)
LINE_WIDTH = 6
FONT_NAME = "freesansbold.ttf"

# game control
MAX_GAMES = 200     # (Req #3) stop automatically after 200 games
MOVE_DELAY_MS = 40  # small delay so you can see the board update

# Symbols
X, O, EMPTY = "X", "O", " "

# =========================
# Board utilities
# =========================
def new_board() -> List[str]:
    return [EMPTY] * 9

def valid_moves(board: List[str]) -> List[int]:
    return [i for i, v in enumerate(board) if v == EMPTY]

def winner(board: List[str]) -> Optional[str]:
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),   # cols
        (0, 4, 8), (2, 4, 6)               # diagonals
    ]
    for a, b, c in wins:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def terminal(board: List[str]) -> bool:
    return winner(board) is not None or not valid_moves(board)

# =========================
# Alpha-Beta Minimax
# (X is maximizing, O is minimizing)
# =========================
def evaluate(board: List[str]) -> int:
    w = winner(board)
    if w == X:
        return +1
    if w == O:
        return -1
    return 0

def minimax_ab(board: List[str], is_max: bool, alpha: int, beta: int) -> int:
    if terminal(board):
        return evaluate(board)

    if is_max:
        best = -10
        for move in valid_moves(board):
            board[move] = X
            val = minimax_ab(board, False, alpha, beta)
            board[move] = EMPTY
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                break   # prune
        return best
    else:
        best = 10
        for move in valid_moves(board):
            board[move] = O
            val = minimax_ab(board, True, alpha, beta)
            board[move] = EMPTY
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                break   # prune
        return best

def best_move_alpha_beta(board: List[str]) -> int:
    """Pick best move for X (maximizer) using alpha-beta pruning."""
    best_score = -10
    best_mv = -1
    for mv in valid_moves(board):
        board[mv] = X
        score = minimax_ab(board, False, alpha=-10, beta=10)
        board[mv] = EMPTY
        if score > best_score:
            best_score = score
            best_mv = mv
    return best_mv

# =========================
# Random player (Req #2)
# =========================
def random_move(board: List[str]) -> int:
    """Choose randomly from VALID moves (no while True)."""
    moves = valid_moves(board)
    if not moves:
        return -1
    return random.choice(moves)

# =========================
# Pygame drawing
# =========================
def draw_board(screen, board: List[str], font):
    screen.fill(BG)
    # grid
    cell = WIDTH // 3
    for i in range(1, 3):
        # vertical lines
        pygame.draw.line(screen, LINE_COLOR, (i*cell, 0), (i*cell, WIDTH), LINE_WIDTH)
        # horizontal lines
        pygame.draw.line(screen, LINE_COLOR, (0, i*cell), (WIDTH, i*cell), LINE_WIDTH)

    # pieces
    for i, v in enumerate(board):
        if v == EMPTY:
            continue
        r, c = divmod(i, 3)
        text = font.render(v, True, X_COLOR if v == X else O_COLOR)
        rect = text.get_rect(center=(c*cell + cell//2, r*cell + cell//2))
        screen.blit(text, rect)

def draw_status(screen, small_font, games_played, x_wins, o_wins, ties):
    status = f"Games: {games_played} | X(AB): {x_wins} | O(Rand): {o_wins} | Ties: {ties}"
    text = small_font.render(status, True, (20, 20, 20))
    screen.blit(text, (10, WIDTH + 10))

# =========================
# Game loop (Req #1 & #3)
# =========================
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Alpha-Beta (X) vs Random (O)")
    big_font = pygame.font.Font(FONT_NAME, 120)
    small_font = pygame.font.Font(FONT_NAME, 20)
    clock = pygame.time.Clock()

    board = new_board()
    turn = X  # X = Alpha-Beta, O = Random
    games_played = 0
    x_wins = o_wins = ties = 0

    running = True
    while running:
        # handle user click -> quit early and print results
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                running = False

        # stop automatically after MAX_GAMES (Req #3)
        if games_played >= MAX_GAMES:
            break

        # if game ongoing, make one move per frame
        if not terminal(board):
            if turn == X:
                mv = best_move_alpha_beta(board)
                board[mv] = X
                turn = O
            else:
                mv = random_move(board)  # valid-only choice (Req #2)
                if mv != -1:
                    board[mv] = O
                turn = X
            pygame.time.delay(MOVE_DELAY_MS)
        else:
            # record result
            w = winner(board)
            if w == X:
                x_wins += 1
            elif w == O:
                o_wins += 1
            else:
                ties += 1
            games_played += 1

            # reset for next game
            board = new_board()
            turn = X

        # draw frame
        draw_board(screen, board, big_font)
        draw_status(screen, small_font, games_played, x_wins, o_wins, ties)
        pygame.display.flip()
        clock.tick(60)

    # Print final results to console (and also show briefly on screen)
    print("\n=== RESULTS ===")
    print(f"Games: {games_played}")
    print(f"X (Alpha-Beta) wins: {x_wins}")
    print(f"O (Random) wins:    {o_wins}")
    print(f"Ties:               {ties}\n")

    # brief on-screen summary
    screen.fill(BG)
    msg_font = pygame.font.Font(FONT_NAME, 28)
    lines = [
        "Final Results",
        f"Games: {games_played}",
        f"X (Alpha-Beta) wins: {x_wins}",
        f"O (Random) wins:    {o_wins}",
        f"Ties:               {ties}",
        "Window will close..."
    ]
    y = 60
    for line in lines:
        t = msg_font.render(line, True, (20, 20, 20))
        screen.blit(t, t.get_rect(center=(WIDTH//2, y)))
        y += 40
    pygame.display.flip()
    pygame.time.delay(1800)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
