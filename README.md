# Tic-Tac-Toe: Alpha-Beta Minimax (X) vs Random (O)

---

## 📘 Overview

This project implements a **Tic-Tac-Toe game** where the computer (using **Alpha-Beta Minimax**) plays as **X** and the opponent plays as **O** using **Random moves**. The game runs up to **200 games** or until the user clicks to exit. The results of the games (win/loss/tie) are automatically recorded and displayed after all games have finished.

Key features:
- **Alpha-Beta Minimax** for **X (AI)**: Uses pruning to optimize decision-making.
- **Random Player** for **O**: Chooses valid random moves.
- **Auto stop after 200 games**: Automatically stops after 200 games and prints results.

---

## ⚙️ Features

- **Alpha-Beta Minimax AI**: The computer's decision-making is optimized using **Minimax with Alpha-Beta pruning**.
- **Random Player (O)**: The opponent (O) makes random valid moves.
- **Game Count**: The game automatically stops after 200 games and prints the results.
- **Graphical Interface**: The game interface is powered by **pygame** with a visual grid, displaying ongoing results.

---

## 🧩 Algorithm Used: Alpha-Beta Minimax

The **Alpha-Beta Minimax** algorithm is a strategy for two-player games, maximizing the player's chances of winning and minimizing the opponent's. Here, **X** is the maximizer and **O** the minimizer.

### **Key points:**
- **Alpha-Beta Pruning**: This technique is used to reduce the number of nodes evaluated in the Minimax algorithm, improving performance.
- **Time Complexity**: Alpha-Beta pruning can reduce the time complexity of the standard Minimax algorithm from **O(b^d)** to **O(b^(d/2))**, where `b` is the branching factor and `d` is the depth of the game tree.

---


## 🚀 How It Works

1. The **game grid** is displayed using `pygame`. Players can click to make moves. The **computer** (AI) plays as **X** using the **Alpha-Beta Minimax** algorithm.
2. **O** plays randomly. The AI makes moves based on the Minimax algorithm and its pruning for efficient decision-making.
3. The game continues until either:
   - 200 games are completed, or
   - The user clicks the window, which stops the game.
4. After the games are done, the results (X wins, O wins, and ties) are shown.

---

