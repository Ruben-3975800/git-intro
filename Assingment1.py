# -*- coding: utf-8 -*-
"""
Created on Wed Dec 13 14:23:32 2026

@author: Surface
"""


import numpy as np
#import matplotlib.pyplot as plt
from maze_env import make_maze, plot_maze

# opdracht B

# Genereer een doolhof van 7 bij 7 met een vaste seed.
# Door dezelfde seed te gebruiken, krijg je steeds hetzelfde doolhof.
maze, start = make_maze(n=7, seed=12345)

print("Doolhof met vaste seed:")
print(maze)

print("Startpositie:")
print(start)


# Genereer nog een doolhof met dezelfde seed.
maze2, start2 = make_maze(n=7, seed=12345)

# Controleer of beide doolhoven hetzelfde zijn.
print("Zijn de doolhoven hetzelfde?")
print(np.array_equal(maze, maze2))


# Genereer een doolhof zonder vaste seed.
# Hierdoor wordt een willekeurig doolhof gegenereerd.
maze_random, start_random = make_maze(n=7)

print("Doolhof zonder vaste seed:")
print(maze_random)

# opdracht C

# Laat het doolhof zien met de startpositie.
plot_maze(maze, start)

# Geeft het aantal rijen aan van het doolhof.
# Dit is hetzelfde als het aantal kolommen.
n = maze.shape[0]

# Zoek alle open vakjes aan de buitenrand van het doolhof.
# True betekent een muur en False betekent een open vakje.

# Maak een lege lijst voor de uitgangen.
exits = []

for r in range(n):
    for c in range(n):

        # Controleer of de positie op de rand ligt.
        on_boundary = (
            r == 0 or
            r == n - 1 or
            c == 0 or
            c == n - 1)

        # Controleer of het vakje op de rand ligt
        # en of het vakje open is.
        if on_boundary and not maze[r, c]:
            exits.append((r, c))

print("Mogelijke uitgangen:")
print(exits)



# OPDRACHT D


# Maak een pad door het doolhof.
# Iedere positie bestaat uit een rij- en kolomnummer.

path = np.array([
    [3, 3],
    [2, 3],
    [1, 3],
    [1, 2],
    [1, 1],
    [2, 1],
    [3, 1],
    [4, 1],
    [5, 1],
    [5, 2],
    [5, 3],
    [6, 3]
])




plot_maze(maze, start, path=path)



# OPDRACHT E 


def check_path(maze, start, path):
    """
    Controleert of een pad door het doolhof geldig is.

    4 condities:
    1. Het pad begint bij de startpositie.
    2. Het pad eindigt bij een uitgang.
    3. Het pad gaat alleen door open vakjes.
    4. Iedere volgende positie is een buur van de vorige.
    """

    # Zet het pad om naar een NumPy-array.
    path = np.array(path)

   

    # Voorwaarde 1: controleer de startpositie.
    if not np.array_equal(path[0], start):
        print("Ongeldig: het pad begint niet bij de start.")
        return False

    # Voorwaarde 2: controleer of het eindpunt een uitgang is.
    n = maze.shape[0]
    end_row, end_col = path[-1]

    # Controleer eerst of het eindpunt binnen het doolhof ligt.
    if not (0 <= end_row < n and 0 <= end_col < n):
        print("Ongeldig: het eindpunt ligt buiten het doolhof.")
        return False

    # Een uitgang ligt op de buitenrand van het doolhof.
    is_exit = (
        end_row == 0 or
        end_row == n - 1 or
        end_col == 0 or
        end_col == n - 1
    )

    if not is_exit:
        print("Ongeldig: het pad eindigt niet bij een uitgang.")
        return False

    # Voorwaarde 3: controleer of alle posities open zijn.
    for position in path:
        r, c = position

        # Controleer of de positie binnen de grenzen ligt.
        if not (0 <= r < n and 0 <= c < n):
            print("Ongeldig: een positie ligt buiten het doolhof.")
            return False

        # True betekent dat het vakje een muur is.
        if maze[r, c]:
            print("Ongeldig: het pad gaat door een muur.")
            return False

    # Voorwaarde 4: controleer of iedere stap een buur is.
    for i in range(len(path) - 1):

        # Bepaal het verschil tussen twee opeenvolgende posities.
        difference = np.abs(path[i + 1] - path[i])

        # De som moet precies 1 zijn:
        # één stap omhoog, omlaag, links of rechts.
        if np.sum(difference) != 1:
            print("Ongeldig: twee posities zijn geen buren.")
            return False

    # Als alle controles zijn geslaagd, is het pad geldig.
    print("Het pad is geldig")
    return True


# Controleer je zelfgekozen pad.
valid = check_path(maze, start, path)

# Plot het pad als het geldig is.
if valid:
    plot_maze(maze, start, path=path)
