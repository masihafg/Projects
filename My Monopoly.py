import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import math

# ─────────────────────────────────────────────
#  GAME DATA
# ─────────────────────────────────────────────

BOARD_SQUARES = [
    {"name": "GO",               "type": "go",      "color": None,       "price": 0,   "rent": [0]},
    {"name": "Mediterranean Ave","type": "property", "color": "purple",   "price": 60,  "rent": [2,10,30,90,160,250]},
    {"name": "Community Chest",  "type": "chest",   "color": None,       "price": 0,   "rent": [0]},
    {"name": "Baltic Ave",       "type": "property", "color": "purple",   "price": 60,  "rent": [4,20,60,180,320,450]},
    {"name": "Income Tax",       "type": "tax",     "color": None,       "price": 200, "rent": [0]},
    {"name": "Reading Railroad", "type": "railroad", "color": "black",   "price": 200, "rent": [25,50,100,200]},
    {"name": "Oriental Ave",     "type": "property", "color": "lightblue","price": 100, "rent": [6,30,90,270,400,550]},
    {"name": "Chance",           "type": "chance",  "color": None,       "price": 0,   "rent": [0]},
    {"name": "Vermont Ave",      "type": "property", "color": "lightblue","price": 100, "rent": [6,30,90,270,400,550]},
    {"name": "Connecticut Ave",  "type": "property", "color": "lightblue","price": 120, "rent": [8,40,100,300,450,600]},
    {"name": "Jail / Just Visiting","type":"jail",  "color": None,       "price": 0,   "rent": [0]},
    {"name": "St. Charles Place","type": "property", "color": "pink",    "price": 140, "rent": [10,50,150,450,625,750]},
    {"name": "Electric Company", "type": "utility", "color": "white",    "price": 150, "rent": [0]},
    {"name": "States Ave",       "type": "property", "color": "pink",    "price": 140, "rent": [10,50,150,450,625,750]},
    {"name": "Virginia Ave",     "type": "property", "color": "pink",    "price": 160, "rent": [12,60,180,500,700,900]},
    {"name": "Pennsylvania RR",  "type": "railroad", "color": "black",   "price": 200, "rent": [25,50,100,200]},
    {"name": "St. James Place",  "type": "property", "color": "orange",  "price": 180, "rent": [14,70,200,550,750,950]},
    {"name": "Community Chest",  "type": "chest",   "color": None,       "price": 0,   "rent": [0]},
    {"name": "Tennessee Ave",    "type": "property", "color": "orange",  "price": 180, "rent": [14,70,200,550,750,950]},
    {"name": "New York Ave",     "type": "property", "color": "orange",  "price": 200, "rent": [16,80,220,600,800,1000]},
    {"name": "Free Parking",     "type": "parking", "color": None,       "price": 0,   "rent": [0]},
    {"name": "Kentucky Ave",     "type": "property", "color": "red",     "price": 220, "rent": [18,90,250,700,875,1050]},
    {"name": "Chance",           "type": "chance",  "color": None,       "price": 0,   "rent": [0]},
    {"name": "Indiana Ave",      "type": "property", "color": "red",     "price": 220, "rent": [18,90,250,700,875,1050]},
    {"name": "Illinois Ave",     "type": "property", "color": "red",     "price": 240, "rent": [20,100,300,750,925,1100]},
    {"name": "B&O Railroad",     "type": "railroad", "color": "black",   "price": 200, "rent": [25,50,100,200]},
    {"name": "Atlantic Ave",     "type": "property", "color": "yellow",  "price": 260, "rent": [22,110,330,800,975,1150]},
    {"name": "Ventnor Ave",      "type": "property", "color": "yellow",  "price": 260, "rent": [22,110,330,800,975,1150]},
    {"name": "Water Works",      "type": "utility", "color": "white",    "price": 150, "rent": [0]},
    {"name": "Marvin Gardens",   "type": "property", "color": "yellow",  "price": 280, "rent": [24,120,360,850,1025,1200]},
    {"name": "Go To Jail",       "type": "gotojail","color": None,       "price": 0,   "rent": [0]},
    {"name": "Pacific Ave",      "type": "property", "color": "green",   "price": 300, "rent": [26,130,390,900,1100,1275]},
    {"name": "North Carolina Ave","type":"property", "color": "green",   "price": 300, "rent": [26,130,390,900,1100,1275]},
    {"name": "Community Chest",  "type": "chest",   "color": None,       "price": 0,   "rent": [0]},
    {"name": "Pennsylvania Ave", "type": "property", "color": "green",   "price": 320, "rent": [28,150,450,1000,1200,1400]},
    {"name": "Short Line RR",    "type": "railroad", "color": "black",   "price": 200, "rent": [25,50,100,200]},
    {"name": "Chance",           "type": "chance",  "color": None,       "price": 0,   "rent": [0]},
    {"name": "Park Place",       "type": "property", "color": "darkblue","price": 350, "rent": [35,175,500,1100,1300,1500]},
    {"name": "Luxury Tax",       "type": "tax",     "color": None,       "price": 100, "rent": [0]},
    {"name": "Boardwalk",        "type": "property", "color": "darkblue","price": 400, "rent": [50,200,600,1400,1700,2000]},
]

COLOR_GROUPS = {
    "purple":   [1, 3],
    "lightblue":[6, 8, 9],
    "pink":     [11, 13, 14],
    "orange":   [16, 18, 19],
    "red":      [21, 23, 24],
    "yellow":   [26, 27, 29],
    "green":    [31, 32, 34],
    "darkblue": [37, 39],
}

CHANCE_CARDS = [
    "Advance to GO. Collect $200.",
    "Advance to Illinois Ave.",
    "Advance to St. Charles Place.",
    "Advance to nearest Railroad.",
    "Bank pays you dividend of $50.",
    "Get out of jail free.",
    "Go back 3 spaces.",
    "Go directly to Jail.",
    "Make general repairs: $25/house, $100/hotel.",
    "Pay poor tax of $15.",
    "Take a trip to Reading Railroad.",
    "You have been elected Chairman. Pay $50 to each player.",
    "Your building loan matures. Collect $150.",
    "You won a crossword competition. Collect $100.",
]

CHEST_CARDS = [
    "Advance to GO. Collect $200.",
    "Bank error in your favor. Collect $200.",
    "Doctor's fees. Pay $50.",
    "From sale of stock you get $50.",
    "Get out of jail free.",
    "Go directly to Jail.",
    "Grand Opera Night. Collect $50 from each player.",
    "Holiday Fund matures. Collect $100.",
    "Income tax refund. Collect $20.",
    "It is your birthday. Collect $10 from each player.",
    "Life insurance matures. Collect $100.",
    "Pay hospital fees of $100.",
    "Pay school fees of $150.",
    "Receive $25 consultancy fee.",
    "You inherit $100.",
    "You have won second prize in a beauty contest. Collect $10.",
]

PLAYER_COLORS = ["#E74C3C", "#3498DB", "#2ECC71", "#F39C12"]
PLAYER_TOKENS  = ["🚗", "🎩", "🐶", "⛵"]

HOUSE_COST = {
    "purple": 50, "lightblue": 50, "pink": 100, "orange": 100,
    "red": 150, "yellow": 150, "green": 200, "darkblue": 200
}

# ─────────────────────────────────────────────
#  PLAYER
# ─────────────────────────────────────────────

class Player:
    def __init__(self, name, color, token, pid):
        self.name      = name
        self.color     = color
        self.token     = token
        self.pid       = pid
        self.money     = 1500
        self.position  = 0
        self.in_jail   = False
        self.jail_turns= 0
        self.properties= []   # list of square indices
        self.houses    = {}   # {square_index: count}  5=hotel
        self.jail_card = False
        self.bankrupt  = False

    def pay(self, amount):
        self.money -= amount
        return self.money >= 0

    def receive(self, amount):
        self.money += amount

# ─────────────────────────────────────────────
#  MONOPOLY GUI
# ─────────────────────────────────────────────

class MonopolyGame:
    CELL_SIZE = 70
    BOARD_CELLS = 11   # cells per side incl. corners

    def __init__(self, root):
        self.root = root
        self.root.title("🎲 Monopoly")
        self.root.configure(bg="#1a472a")
        self.root.resizable(True, True)

        self.players       = []
        self.current_idx   = 0
        self.dice          = (0, 0)
        self.doubles_count = 0
        self.game_started  = False
        self.chance_deck   = CHANCE_CARDS[:]
        self.chest_deck    = CHEST_CARDS[:]
        random.shuffle(self.chance_deck)
        random.shuffle(self.chest_deck)

        self._build_setup_screen()

    # ──────────────── SETUP SCREEN ────────────────

    def _build_setup_screen(self):
        self.setup_frame = tk.Frame(self.root, bg="#1a472a")
        self.setup_frame.pack(expand=True, fill="both", padx=40, pady=40)

        tk.Label(self.setup_frame, text="🎲 MONOPOLY", font=("Arial Black", 36, "bold"),
                 bg="#1a472a", fg="#f0e68c").pack(pady=10)
        tk.Label(self.setup_frame, text="Classic Board Game", font=("Arial", 14),
                 bg="#1a472a", fg="#a9d18e").pack()

        tk.Label(self.setup_frame, text="Number of Players:", font=("Arial", 14, "bold"),
                 bg="#1a472a", fg="white").pack(pady=(30, 5))
        self.num_var = tk.IntVar(value=2)
        for n in range(2, 5):
            tk.Radiobutton(self.setup_frame, text=f"{n} Players", variable=self.num_var,
                           value=n, font=("Arial", 12), bg="#1a472a", fg="white",
                           selectcolor="#2d6a4f", activebackground="#1a472a",
                           activeforeground="white").pack()

        tk.Label(self.setup_frame, text="Player Names:", font=("Arial", 14, "bold"),
                 bg="#1a472a", fg="white").pack(pady=(20, 5))
        self.name_entries = []
        default_names = ["Alice", "Bob", "Charlie", "Diana"]
        for i in range(4):
            f = tk.Frame(self.setup_frame, bg="#1a472a")
            f.pack()
            tk.Label(f, text=f"{PLAYER_TOKENS[i]} Player {i+1}:", font=("Arial", 12),
                     bg="#1a472a", fg=PLAYER_COLORS[i], width=14, anchor="e").pack(side="left")
            e = tk.Entry(f, font=("Arial", 12), width=16)
            e.insert(0, default_names[i])
            e.pack(side="left", padx=5)
            self.name_entries.append(e)

        tk.Button(self.setup_frame, text="▶  Start Game", font=("Arial", 16, "bold"),
                  bg="#f0e68c", fg="#1a472a", relief="flat", cursor="hand2",
                  padx=20, pady=8, command=self._start_game).pack(pady=30)

    def _start_game(self):
        num = self.num_var.get()
        for i in range(num):
            name = self.name_entries[i].get().strip() or f"Player {i+1}"
            self.players.append(Player(name, PLAYER_COLORS[i], PLAYER_TOKENS[i], i))

        self.setup_frame.destroy()
        self.game_started = True
        self._build_game_screen()
        self._refresh_board()
        self._update_info()
        self._log(f"Welcome to Monopoly! {self.players[self.current_idx].name} goes first.")

    # ──────────────── GAME SCREEN ────────────────

    def _build_game_screen(self):
        # Main container
        self.main_frame = tk.Frame(self.root, bg="#1a472a")
        self.main_frame.pack(expand=True, fill="both")

        # Board canvas
        board_size = self.CELL_SIZE * self.BOARD_CELLS
        self.canvas = tk.Canvas(self.main_frame, width=board_size, height=board_size,
                                bg="#c8e6c9", highlightthickness=2,
                                highlightbackground="#2d6a4f")
        self.canvas.grid(row=0, column=0, padx=10, pady=10)

        # Right panel
        self.right = tk.Frame(self.main_frame, bg="#1a472a", width=320)
        self.right.grid(row=0, column=1, sticky="nsew", padx=(0,10), pady=10)
        self.right.grid_propagate(False)

        self._build_right_panel()

    def _build_right_panel(self):
        r = self.right

        # Player info cards
        tk.Label(r, text="Players", font=("Arial", 13, "bold"),
                 bg="#1a472a", fg="#f0e68c").pack(anchor="w", padx=8, pady=(8,2))

        self.player_frames = []
        for p in self.players:
            f = tk.Frame(r, bg="#2d6a4f", relief="ridge", bd=2)
            f.pack(fill="x", padx=8, pady=3)
            tk.Label(f, text=f"{p.token} {p.name}", font=("Arial", 11, "bold"),
                     bg="#2d6a4f", fg=p.color).grid(row=0, column=0, sticky="w", padx=6, pady=2)
            money_lbl = tk.Label(f, text=f"${p.money}", font=("Arial", 11),
                                 bg="#2d6a4f", fg="#f0e68c")
            money_lbl.grid(row=0, column=1, sticky="e", padx=6)
            pos_lbl = tk.Label(f, text="", font=("Arial", 9), bg="#2d6a4f", fg="#a9d18e")
            pos_lbl.grid(row=1, column=0, columnspan=2, sticky="w", padx=6, pady=(0,2))
            self.player_frames.append((f, money_lbl, pos_lbl))

        # Dice display
        dice_frame = tk.Frame(r, bg="#1a472a")
        dice_frame.pack(pady=(10,0))
        tk.Label(dice_frame, text="Dice", font=("Arial", 11, "bold"),
                 bg="#1a472a", fg="#f0e68c").pack()
        self.dice_lbl = tk.Label(dice_frame, text="[ ? ]  [ ? ]",
                                 font=("Arial", 22), bg="#1a472a", fg="white")
        self.dice_lbl.pack()

        # Buttons
        btn_frame = tk.Frame(r, bg="#1a472a")
        btn_frame.pack(pady=8)

        self.roll_btn = tk.Button(btn_frame, text="🎲 Roll Dice",
                                  font=("Arial", 13, "bold"),
                                  bg="#f0e68c", fg="#1a472a", relief="flat",
                                  cursor="hand2", padx=12, pady=6,
                                  command=self._roll_dice)
        self.roll_btn.grid(row=0, column=0, padx=4, pady=3)

        self.end_btn = tk.Button(btn_frame, text="⏭ End Turn",
                                 font=("Arial", 13, "bold"),
                                 bg="#95a5a6", fg="white", relief="flat",
                                 cursor="hand2", padx=12, pady=6,
                                 command=self._end_turn, state="disabled")
        self.end_btn.grid(row=0, column=1, padx=4, pady=3)

        self.buy_btn = tk.Button(btn_frame, text="🏠 Buy House",
                                 font=("Arial", 11), bg="#3498db", fg="white",
                                 relief="flat", cursor="hand2", padx=8, pady=4,
                                 command=self._buy_house)
        self.buy_btn.grid(row=1, column=0, padx=4, pady=3)

        self.prop_btn = tk.Button(btn_frame, text="📋 My Props",
                                  font=("Arial", 11), bg="#9b59b6", fg="white",
                                  relief="flat", cursor="hand2", padx=8, pady=4,
                                  command=self._show_properties)
        self.prop_btn.grid(row=1, column=1, padx=4, pady=3)

        # Log
        tk.Label(r, text="Game Log", font=("Arial", 11, "bold"),
                 bg="#1a472a", fg="#f0e68c").pack(anchor="w", padx=8, pady=(6,2))

        log_frame = tk.Frame(r, bg="#1a472a")
        log_frame.pack(fill="both", expand=True, padx=8, pady=(0,8))

        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side="right", fill="y")

        self.log_text = tk.Text(log_frame, font=("Arial", 9), bg="#0d2414",
                                fg="#a9d18e", wrap="word", state="disabled",
                                yscrollcommand=scrollbar.set, relief="flat",
                                padx=4, pady=4)
        self.log_text.pack(fill="both", expand=True)
        scrollbar.config(command=self.log_text.yview)

    # ──────────────── BOARD DRAWING ────────────────

    def _get_cell_coords(self, index):
        """Returns (x1,y1,x2,y2) for the board cell at given index (0-39)."""
        cs = self.CELL_SIZE
        n  = self.BOARD_CELLS - 1   # 10

        if index == 0:           # bottom-right (GO)
            return (n*cs, n*cs, (n+1)*cs, (n+1)*cs)
        elif index <= 9:         # bottom row right→left
            col = n - index
            return (col*cs, n*cs, (col+1)*cs, (n+1)*cs)
        elif index == 10:        # bottom-left (Jail)
            return (0, n*cs, cs, (n+1)*cs)
        elif index <= 19:        # left column bottom→top
            row = n - (index - 10)
            return (0, row*cs, cs, (row+1)*cs)
        elif index == 20:        # top-left (Free Parking)
            return (0, 0, cs, cs)
        elif index <= 29:        # top row left→right
            col = index - 20
            return (col*cs, 0, (col+1)*cs, cs)
        elif index == 30:        # top-right (Go To Jail)
            return (n*cs, 0, (n+1)*cs, cs)
        else:                   # right column top→bottom
            row = index - 30
            return (n*cs, row*cs, (n+1)*cs, (row+1)*cs)

    def _cell_center(self, index):
        x1, y1, x2, y2 = self._get_cell_coords(index)
        return ((x1+x2)//2, (y1+y2)//2)

    def _refresh_board(self):
        self.canvas.delete("all")
        cs = self.CELL_SIZE
        n  = self.BOARD_CELLS - 1

        # Board background
        self.canvas.create_rectangle(0, 0, cs*(n+1), cs*(n+1),
                                     fill="#c8e6c9", outline="")

        # Center logo area
        padding = cs + 2
        self.canvas.create_rectangle(padding, padding,
                                     cs*(n+1)-padding, cs*(n+1)-padding,
                                     fill="#e8f5e9", outline="#4CAF50", width=2)
        self.canvas.create_text(cs*(n+1)//2, cs*(n+1)//2 - 30,
                                text="MONOPOLY", font=("Arial Black", 22, "bold"),
                                fill="#1a472a")
        self.canvas.create_text(cs*(n+1)//2, cs*(n+1)//2 + 10,
                                text="Classic Edition", font=("Arial", 11, "italic"),
                                fill="#2d6a4f")

        # Draw cells
        for idx, sq in enumerate(BOARD_SQUARES):
            x1, y1, x2, y2 = self._get_cell_coords(idx)
            # Cell background
            bg = "#e8f5e9"
            if sq["type"] == "go":      bg = "#d4edda"
            elif sq["type"] == "jail":  bg = "#fff3cd"
            elif sq["type"] == "gotojail": bg = "#f8d7da"
            elif sq["type"] == "parking":  bg = "#d1ecf1"
            elif sq["type"] == "tax":   bg = "#ffeaa7"
            elif sq["type"] == "chance": bg = "#ffeaa7"
            elif sq["type"] == "chest":  bg = "#e8d5f5"

            self.canvas.create_rectangle(x1, y1, x2, y2,
                                         fill=bg, outline="#4CAF50", width=1)

            # Color stripe for properties
            if sq["type"] == "property" and sq["color"]:
                color_map = {
                    "purple": "#8B008B", "lightblue": "#87CEEB",
                    "pink": "#FF69B4",   "orange": "#FFA500",
                    "red": "#FF0000",    "yellow": "#FFD700",
                    "green": "#008000",  "darkblue": "#00008B",
                }
                c = color_map.get(sq["color"], "#888")

                # Stripe orientation based on position
                stripe_w = 12
                if 1 <= idx <= 9:    # bottom
                    self.canvas.create_rectangle(x1, y2-stripe_w, x2, y2, fill=c, outline="")
                elif 11 <= idx <= 19: # left
                    self.canvas.create_rectangle(x1, y1, x1+stripe_w, y2, fill=c, outline="")
                elif 21 <= idx <= 29: # top
                    self.canvas.create_rectangle(x1, y1, x2, y1+stripe_w, fill=c, outline="")
                elif 31 <= idx <= 39: # right
                    self.canvas.create_rectangle(x2-stripe_w, y1, x2, y2, fill=c, outline="")

            # Name text (short)
            cx, cy = (x1+x2)//2, (y1+y2)//2
            short = sq["name"].replace(" Ave", "").replace(" Place", "").replace(" Gardens","")
            short = short.replace(" Railroad","RR").replace(" Company","Co")
            if len(short) > 10:
                words = short.split()
                short = "\n".join(words[:2]) if len(words) >= 2 else short[:10]

            is_corner = idx in (0, 10, 20, 30)
            font_size = 7 if not is_corner else 9
            self.canvas.create_text(cx, cy, text=short,
                                    font=("Arial", font_size, "bold" if is_corner else "normal"),
                                    fill="#1a472a", justify="center",
                                    width=x2-x1-4)

            # Price tag
            if sq["price"] > 0:
                self.canvas.create_text(cx, y2-6 if idx not in (0,10,20,30) else cy+18,
                                        text=f"${sq['price']}",
                                        font=("Arial", 6), fill="#555")

            # Houses/hotel indicators
            houses = 0
            owner_pid = None
            for p in self.players:
                if idx in p.properties:
                    owner_pid = p.pid
                    houses = p.houses.get(idx, 0)
                    break

            # Ownership dot
            if owner_pid is not None:
                dot_color = self.players[owner_pid].color
                self.canvas.create_oval(x1+2, y1+2, x1+10, y1+10,
                                        fill=dot_color, outline="white", width=1)
                if houses > 0:
                    htext = "H" if houses == 5 else str(houses)
                    hcolor = "#e74c3c" if houses == 5 else "#27ae60"
                    self.canvas.create_text(x1+6, y1+6, text=htext,
                                            font=("Arial", 6, "bold"), fill="white")

        # Draw player tokens
        token_offsets = [(-12,-10),(12,-10),(-12,10),(12,10)]
        for p in self.players:
            if p.bankrupt:
                continue
            cx, cy = self._cell_center(p.position)
            ox, oy = token_offsets[p.pid]
            self.canvas.create_oval(cx+ox-10, cy+oy-10, cx+ox+10, cy+oy+10,
                                    fill=p.color, outline="white", width=2)
            self.canvas.create_text(cx+ox, cy+oy, text=p.token, font=("Arial", 10))

    def _update_info(self):
        for i, p in enumerate(self.players):
            f, mlbl, plbl = self.player_frames[i]
            status = " 🔒JAIL" if p.in_jail else (" 💀" if p.bankrupt else "")
            mlbl.config(text=f"${p.money}{status}")
            plbl.config(text=f"@ {BOARD_SQUARES[p.position]['name']}")
            # Highlight current player
            highlight = "#3d8b5e" if i == self.current_idx else "#2d6a4f"
            f.config(bg=highlight)
            for child in f.winfo_children():
                child.config(bg=highlight)

    def _log(self, msg):
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"• {msg}\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    # ──────────────── DICE & MOVEMENT ────────────────

    def _roll_dice(self):
        p = self.players[self.current_idx]
        if p.bankrupt:
            self._end_turn(); return

        d1, d2 = random.randint(1,6), random.randint(1,6)
        self.dice = (d1, d2)
        doubles = (d1 == d2)

        dice_faces = ["⚀","⚁","⚂","⚃","⚄","⚅"]
        self.dice_lbl.config(text=f"{dice_faces[d1-1]}  {dice_faces[d2-1]}")
        self._log(f"{p.name} rolled {d1}+{d2}={d1+d2}{' (DOUBLES!)' if doubles else ''}")

        # Jail logic
        if p.in_jail:
            if doubles:
                p.in_jail = False
                p.jail_turns = 0
                self._log(f"{p.name} rolled doubles and got out of jail!")
            else:
                p.jail_turns += 1
                if p.jail_turns >= 3:
                    p.pay(50)
                    p.in_jail = False
                    p.jail_turns = 0
                    self._log(f"{p.name} paid $50 fine to leave jail.")
                else:
                    self._log(f"{p.name} stays in jail (turn {p.jail_turns}/3).")
                    self.roll_btn.config(state="disabled")
                    self.end_btn.config(state="normal")
                    self._update_info()
                    return

        if doubles:
            self.doubles_count += 1
            if self.doubles_count >= 3:
                self._log(f"{p.name} rolled 3 doubles in a row — Go to Jail!")
                self._send_to_jail(p)
                self.roll_btn.config(state="disabled")
                self.end_btn.config(state="normal")
                self._update_info()
                self._refresh_board()
                return
        else:
            self.doubles_count = 0

        # Move
        old = p.position
        p.position = (p.position + d1 + d2) % 40

        # Passed GO
        if p.position < old and not (old == 30):  # not sent to jail
            p.receive(200)
            self._log(f"{p.name} passed GO! Collected $200.")

        self._log(f"{p.name} moves to {BOARD_SQUARES[p.position]['name']}")
        self._refresh_board()
        self._update_info()
        self._process_square(p)

        if doubles and not p.in_jail:
            self._log(f"{p.name} rolled doubles — roll again!")
            # keep roll_btn enabled
        else:
            self.roll_btn.config(state="disabled")
            self.end_btn.config(state="normal")

    def _process_square(self, p):
        sq = BOARD_SQUARES[p.position]

        if sq["type"] == "go":
            pass

        elif sq["type"] == "gotojail":
            self._send_to_jail(p)

        elif sq["type"] == "tax":
            amount = sq["price"]
            p.pay(amount)
            self._log(f"{p.name} pays ${amount} tax.")
            self._check_bankruptcy(p)

        elif sq["type"] == "chance":
            self._draw_card(p, "chance")

        elif sq["type"] == "chest":
            self._draw_card(p, "chest")

        elif sq["type"] in ("property", "railroad", "utility"):
            owner = self._get_owner(p.position)
            if owner is None:
                # Offer to buy
                self._offer_buy(p, p.position)
            elif owner.pid != p.pid:
                self._pay_rent(p, owner, p.position)
            else:
                self._log(f"{p.name} already owns this.")

        self._update_info()

    def _send_to_jail(self, p):
        p.position = 10
        p.in_jail  = True
        p.jail_turns = 0
        self._log(f"🔒 {p.name} goes to Jail!")
        self._refresh_board()

    def _get_owner(self, sq_idx):
        for p in self.players:
            if sq_idx in p.properties:
                return p
        return None

    def _offer_buy(self, p, sq_idx):
        sq = BOARD_SQUARES[sq_idx]
        if sq["price"] == 0:
            return
        if p.money >= sq["price"]:
            ans = messagebox.askyesno("Buy Property",
                f"{p.name}, buy {sq['name']} for ${sq['price']}?\n"
                f"Your balance: ${p.money}")
            if ans:
                p.pay(sq["price"])
                p.properties.append(sq_idx)
                self._log(f"{p.name} bought {sq['name']} for ${sq['price']}!")
        else:
            self._log(f"{p.name} can't afford {sq['name']} (${sq['price']}).")

    def _pay_rent(self, p, owner, sq_idx):
        sq = BOARD_SQUARES[sq_idx]
        rent = self._calculate_rent(owner, sq_idx)
        self._log(f"{p.name} pays ${rent} rent to {owner.name} for {sq['name']}.")
        p.pay(rent)
        owner.receive(rent)
        self._check_bankruptcy(p, owner)

    def _calculate_rent(self, owner, sq_idx):
        sq = BOARD_SQUARES[sq_idx]
        houses = owner.houses.get(sq_idx, 0)

        if sq["type"] == "railroad":
            rr_count = sum(1 for i in owner.properties if BOARD_SQUARES[i]["type"] == "railroad")
            return sq["rent"][min(rr_count-1, 3)]

        if sq["type"] == "utility":
            util_count = sum(1 for i in owner.properties if BOARD_SQUARES[i]["type"] == "utility")
            multiplier = 10 if util_count >= 2 else 4
            return sum(self.dice) * multiplier

        # Property: check monopoly
        color = sq["color"]
        if color and all(i in owner.properties for i in COLOR_GROUPS.get(color, [])):
            if houses == 0:
                return sq["rent"][0] * 2  # double rent for monopoly
        return sq["rent"][min(houses, len(sq["rent"])-1)]

    # ──────────────── CARDS ────────────────

    def _draw_card(self, p, deck_type):
        if deck_type == "chance":
            if not self.chance_deck:
                self.chance_deck = CHANCE_CARDS[:]
                random.shuffle(self.chance_deck)
            card = self.chance_deck.pop()
            title = "🃏 Chance"
        else:
            if not self.chest_deck:
                self.chest_deck = CHEST_CARDS[:]
                random.shuffle(self.chest_deck)
            card = self.chest_deck.pop()
            title = "📦 Community Chest"

        messagebox.showinfo(title, f"{p.name} draws:\n\n\"{card}\"")
        self._log(f"{p.name}: {card}")
        self._apply_card(p, card)

    def _apply_card(self, p, card):
        c = card.lower()
        if "advance to go" in c:
            p.receive(200); p.position = 0
            self._refresh_board()
        elif "go directly to jail" in c:
            self._send_to_jail(p)
        elif "bank error" in c or "bank pays" in c or "dividend" in c:
            p.receive(200)
        elif "doctor" in c:
            p.pay(50)
        elif "sale of stock" in c:
            p.receive(50)
        elif "grand opera" in c or "birthday" in c or "elected chairman" in c:
            amount = 50 if "opera" in c or "chairman" in c else 10
            for other in self.players:
                if other.pid != p.pid and not other.bankrupt:
                    other.pay(amount)
                    p.receive(amount)
        elif "holiday fund" in c or "life insurance" in c or "building loan" in c:
            p.receive(100)
        elif "income tax refund" in c:
            p.receive(20)
        elif "hospital" in c:
            p.pay(100)
        elif "school fees" in c:
            p.pay(150)
        elif "consultancy" in c:
            p.receive(25)
        elif "inherit" in c or "beauty contest" in c:
            p.receive(100 if "inherit" in c else 10)
        elif "poor tax" in c:
            p.pay(15)
        elif "crossword" in c or "won" in c:
            p.receive(100)
        elif "back 3 spaces" in c:
            p.position = (p.position - 3) % 40
            self._refresh_board()
            self._process_square(p)
        elif "reading railroad" in c or "trip to reading" in c:
            old = p.position
            p.position = 5
            if p.position < old: p.receive(200)
            self._refresh_board()
            self._process_square(p)
        elif "illinois" in c:
            old = p.position
            p.position = 24
            if p.position < old: p.receive(200)
            self._refresh_board()
            self._process_square(p)
        elif "st. charles" in c:
            old = p.position
            p.position = 11
            if p.position < old: p.receive(200)
            self._refresh_board()
            self._process_square(p)
        elif "nearest railroad" in c:
            rrs = [5, 15, 25, 35]
            for rr in sorted(rrs):
                if rr > p.position:
                    p.position = rr; break
            else:
                p.position = rrs[0]; p.receive(200)
            self._refresh_board()
            self._process_square(p)
        elif "general repairs" in c:
            total = sum(25 * min(p.houses.get(i,0),4) + 100 * (1 if p.houses.get(i,0)==5 else 0)
                        for i in p.properties)
            p.pay(total)
            self._log(f"{p.name} pays ${total} for repairs.")
        elif "get out of jail" in c:
            p.jail_card = True
            self._log(f"{p.name} keeps a Get Out of Jail Free card.")

        self._update_info()
        self._check_bankruptcy(p)

    # ──────────────── HOUSES ────────────────

    def _buy_house(self):
        p = self.players[self.current_idx]
        if p.bankrupt:
            return

        eligible = []
        for color, indices in COLOR_GROUPS.items():
            if all(i in p.properties for i in indices):
                for i in indices:
                    houses = p.houses.get(i, 0)
                    if houses < 5:
                        eligible.append((i, color, houses))

        if not eligible:
            messagebox.showinfo("Buy House", "You have no complete colour sets to build on.")
            return

        # Build selection dialog
        win = tk.Toplevel(self.root)
        win.title("Buy House / Hotel")
        win.configure(bg="#1a472a")
        win.grab_set()

        tk.Label(win, text="Select property to build on:",
                 font=("Arial", 12, "bold"), bg="#1a472a", fg="white").pack(pady=10, padx=20)

        listbox = tk.Listbox(win, font=("Arial", 11), width=40, height=min(len(eligible),8),
                             bg="#2d6a4f", fg="white", selectbackground="#f0e68c",
                             selectforeground="#1a472a")
        listbox.pack(padx=20, pady=5)

        for i, color, houses in eligible:
            hcost = HOUSE_COST.get(color, 100)
            hlabel = "Hotel" if houses == 4 else f"House ({houses+1}/5)"
            listbox.insert("end", f"{BOARD_SQUARES[i]['name']}  —  {hlabel}  ${hcost}")

        def confirm():
            sel = listbox.curselection()
            if not sel:
                return
            idx2, color, houses = eligible[sel[0]]
            hcost = HOUSE_COST.get(color, 100)
            if p.money < hcost:
                messagebox.showerror("Not enough money", f"You need ${hcost}.")
                return
            p.pay(hcost)
            p.houses[idx2] = houses + 1
            label = "hotel" if houses+1 == 5 else "house"
            self._log(f"{p.name} built a {label} on {BOARD_SQUARES[idx2]['name']} (${hcost}).")
            self._update_info()
            self._refresh_board()
            win.destroy()

        tk.Button(win, text="✅ Build", font=("Arial", 12, "bold"),
                  bg="#f0e68c", fg="#1a472a", relief="flat", command=confirm).pack(pady=10)

    # ──────────────── PROPERTIES LIST ────────────────

    def _show_properties(self):
        p = self.players[self.current_idx]
        win = tk.Toplevel(self.root)
        win.title(f"{p.name}'s Properties")
        win.configure(bg="#1a472a")
        win.grab_set()

        tk.Label(win, text=f"{p.token} {p.name}  |  ${p.money}",
                 font=("Arial", 13, "bold"), bg="#1a472a", fg=p.color).pack(pady=10, padx=20)

        if not p.properties:
            tk.Label(win, text="No properties yet.", font=("Arial", 11),
                     bg="#1a472a", fg="white").pack(padx=20, pady=10)
        else:
            for idx in sorted(p.properties):
                sq = BOARD_SQUARES[idx]
                houses = p.houses.get(idx, 0)
                h_str = " 🏨HOTEL" if houses==5 else (f" 🏠x{houses}" if houses>0 else "")
                color_dot = "⬛" if not sq["color"] else "🟪"
                color_map2 = {
                    "purple":"🟣","lightblue":"🔵","pink":"🩷","orange":"🟠",
                    "red":"🔴","yellow":"🟡","green":"🟢","darkblue":"💙",
                    "black":"⬛","white":"⬜"
                }
                dot = color_map2.get(sq.get("color",""), "⬜")
                tk.Label(win, text=f"{dot} {sq['name']}  —  ${sq['price']}{h_str}",
                         font=("Arial", 10), bg="#2d6a4f", fg="white",
                         anchor="w").pack(fill="x", padx=20, pady=2)

        tk.Button(win, text="Close", font=("Arial", 11),
                  bg="#95a5a6", fg="white", relief="flat",
                  command=win.destroy).pack(pady=10)

    # ──────────────── BANKRUPTCY ────────────────

    def _check_bankruptcy(self, p, creditor=None):
        if p.money < 0:
            # Try to sell houses first
            if p.houses:
                for sq_idx in list(p.houses.keys()):
                    color = BOARD_SQUARES[sq_idx].get("color","")
                    sell_price = HOUSE_COST.get(color, 100) // 2
                    while p.houses.get(sq_idx, 0) > 0 and p.money < 0:
                        p.houses[sq_idx] -= 1
                        if p.houses[sq_idx] == 0:
                            del p.houses[sq_idx]
                        p.receive(sell_price)
                        self._log(f"{p.name} sold a house on {BOARD_SQUARES[sq_idx]['name']} for ${sell_price}.")
                    if p.money >= 0:
                        break

            if p.money < 0:
                p.bankrupt = True
                if creditor:
                    # Transfer properties
                    for prop in p.properties:
                        creditor.properties.append(prop)
                    p.properties.clear()
                    creditor.receive(max(0, p.money + abs(p.money)))
                    p.money = 0
                    self._log(f"💀 {p.name} is BANKRUPT! Properties go to {creditor.name}.")
                else:
                    p.properties.clear()
                    p.money = 0
                    self._log(f"💀 {p.name} is BANKRUPT!")
                self._refresh_board()
                self._check_win()

    def _check_win(self):
        active = [p for p in self.players if not p.bankrupt]
        if len(active) == 1:
            winner = active[0]
            self._log(f"🏆 {winner.name} WINS THE GAME!")
            messagebox.showinfo("🏆 Game Over",
                f"Congratulations {winner.token} {winner.name}!\n"
                f"You won with ${winner.money}!")
            self.roll_btn.config(state="disabled")
            self.end_btn.config(state="disabled")

    # ──────────────── TURN MANAGEMENT ────────────────

    def _end_turn(self):
        self.doubles_count = 0
        active = [p for p in self.players if not p.bankrupt]
        if not active:
            return

        # Advance to next non-bankrupt player
        idx = self.current_idx
        for _ in range(len(self.players)):
            idx = (idx + 1) % len(self.players)
            if not self.players[idx].bankrupt:
                break

        self.current_idx = idx
        self.roll_btn.config(state="normal")
        self.end_btn.config(state="disabled")
        self._update_info()
        self._refresh_board()
        p = self.players[self.current_idx]
        jail_str = " (In Jail)" if p.in_jail else ""
        self._log(f"─── {p.name}'s turn{jail_str} ───")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    root.minsize(900, 700)
    game = MonopolyGame(root)
    root.mainloop()