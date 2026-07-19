# formatters.py

def print_section_header(title):
    """Prints a clean, standardized console section banner."""
    print("\n" + "=" * 60)
    print(f" ⚡ {title.upper()} ⚡")
    print("=" * 60)

def print_dijkstra_table(src, distances):
    """Formats Dijkstra array outputs into a scannable ASCII table."""
    print(f"\n[OUTPUT] Shortest Paths from Source Node: {src}")
    print(f"{'-'*38}")
    print(f"{'Destination Node':<18} | {'Minimum Distance':<15}")
    print(f"{'-'*38}")
    for node, dist in enumerate(distances):
        dist_str = "Infinity" if dist == float('inf') else str(dist)
        print(f"Vertex {node:<11} | {dist_str:<15}")
    print(f"{'-'*38}")

def print_sudoku_grid(board, title="Sudoku Board Matrix"):
    """Formats a nested 9x9 list into a standard, clean block puzzle layout."""
    print(f"\n[⚡] {title}:")
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - + - - - - - - + - - - - - -")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("| ", end="")
            
            # Display empty squares (0) as '.' to make it visually readable
            cell = board[i][j]
            display_char = "." if cell == 0 else str(cell)
            
            if j == 8:
                print(display_char)
            else:
                print(display_char + " ", end="")

def print_astar_map(grid, path=None):
    """Prints a 2D matrix map using custom blocks to show paths and barriers."""
    print("\n[OUTPUT] Grid Performance Visualizer:")
    print("Legend: [ . ] Open Space   [ █ ] Blocked Wall   [ * ] Path Taken\n")
    
    path_set = set(path) if path else set()
    
    for r in range(len(grid)):
        row_str = []
        for c in range(len(grid[r])):
            if (r, c) in path_set:
                row_str.append("* ")
            elif grid[r][c] == 1:
                row_str.append("█ ")
            else:
                row_str.append(". ")
        print("   " + "".join(row_str))