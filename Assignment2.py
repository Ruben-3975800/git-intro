


import numpy as np
import matplotlib.pyplot as plt
from collections import deque
from maze_env import make_maze, plot_maze



# OPDRACHT 2 




# STAP 1: MAAK EEN DOOLHOF


# Genereer een doolhof van 7 bij 7 met een vaste seed.
maze, start = make_maze(n=7, seed=12345)

# Laat het doolhof zien.
plot_maze(maze, start)



# STAP 2: INITIALISEER HET ALGORITME


# Maak een wachtrij waarin we posities bewaren
# die we nog moeten onderzoeken.
queue = deque()

# Zet de startpositie om naar een tuple.
start = tuple(start)

# Voeg de startpositie toe aan de wachtrij.
queue.append(start)

# Maak een verzameling waarin we bezochte posities bewaren.
visited = {start}

# Maak een dictionary waarin we bijhouden waar we vandaan komen.
parent = {start: None}

# Definieer de vier mogelijke bewegingsrichtingen.
directions = [
    (-1, 0),  # Omhoog
    (0, 1),   # Rechts
    (1, 0),   # Omlaag
    (0, -1)   # Links
]

# Bewaar het aantal onderzochte posities.
number_of_visited = 0



# STAP 3: ONDERZOEK HET DOOLHOF


# Blijf zoeken zolang de wachtrij niet leeg is.
while queue:

    # Haal de eerste positie uit de wachtrij.
    current = queue.popleft()

    # Haal de rij en kolom uit de huidige positie.
    r, c = current

    # Verhoog het aantal onderzochte posities.
    number_of_visited += 1

    # Controleer of we aan de buitenrand staan.
    on_boundary = (
        r == 0 or
        r == maze.shape[0] - 1 or
        c == 0 or
        c == maze.shape[1] - 1
    )

    # Controleer of de huidige positie een uitgang is.
    if on_boundary and not maze[r, c]:

        # Sla de gevonden uitgang op.
        exit_position = current

        # Stop met zoeken.
        break

    # Onderzoek alle vier de mogelijke richtingen.
    for dr, dc in directions:

        # Bereken de nieuwe positie.
        new_row = r + dr
        new_col = c + dc

        # Maak een tuple van de nieuwe positie.
        next_position = (new_row, new_col)

        # Controleer of de positie binnen het doolhof ligt.
        inside_maze = (
            0 <= new_row < maze.shape[0] and
            0 <= new_col < maze.shape[1]
        )

        # Controleer of de positie geldig is.
        if inside_maze and not maze[new_row, new_col]:

            # Controleer of we deze positie nog niet bezocht hebben.
            if next_position not in visited:

                # Markeer de positie als bezocht.
                visited.add(next_position)

                # Bewaar waar we vandaan kwamen.
                parent[next_position] = current

                # Voeg de positie toe aan de wachtrij.
                queue.append(next_position)

else:
    # Dit gebeurt als er geen uitgang gevonden is.
    exit_position = None



# STAP 4: RESULTAAT TONEN


# Print hoeveel posities onderzocht zijn.
print("Aantal onderzochte posities:", number_of_visited)

# Controleer of er een uitgang gevonden is.
if exit_position is not None:

    print("Uitgang gevonden op:", exit_position)

    # Maak een lijst voor het gevonden pad.
    path = []

    # Begin bij de uitgang.
    current = exit_position

    # Loop terug naar de startpositie.
    while current is not None:

        # Voeg de huidige positie toe aan het pad.
        path.append(current)

        # Ga terug naar de vorige positie.
        current = parent[current]

    # Draai het pad om zodat het bij de start begint.
    path.reverse()

    # Zet het pad om naar een NumPy-array.
    path = np.array(path)

    # Print het gevonden pad.
    print("Gevonden pad:")
    print(path)

    # Laat het gevonden pad zien in het doolhof.
    plot_maze(maze, start, path=path)

else:
    print("Er is geen uitgang gevonden.")
