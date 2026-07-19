# main.py
import sys

# Direct imports since all files are in the same folder
from greedy_dijkstra import run_dijkstra
from sudoku_solver_backtracking import run_sudoku_solver
from heuristic_astar import run_astar_search

def display_menu():
    print("\n" + "="*55)
    print("         CSC2103 DATA STRUCTURES & ALGORITHMS        ")
    print("                    GROUP PROJECT                    ")
    print("="*55)
    print(" 1. Problem 1: Dijkstra's Shortest Path (Greedy)")
    print(" 2. Problem 2: Sudoku Solver (Backtracking)")
    print(" 3. Problem 3: A* Path Finding (Heuristic)")
    print(" 4. Exit Application")
    print("="*55)

def main():
    while True:
        display_menu()
        choice = input("Select an option (1-4): ").strip()
        
        if choice == '1':
            run_dijkstra()
        elif choice == '2':
            run_sudoku_solver()
        elif choice == '3':
            run_astar_search()
        elif choice == '4':
            print("\nExiting application. Goodbye!")
            sys.exit()
        else:
            print("\n[ERROR] Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()