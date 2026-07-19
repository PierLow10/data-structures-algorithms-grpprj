# heuristic_astar.py
import heapq
# IMPORT FORMATTERS HERE
from formatters import print_section_header, print_astar_map

class AStarSolver:
    def __init__(self, grid):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows > 0 else 0
        
    def get_manhattan_heuristic(self, current, goal):
        x1, y1 = current
        x2, y2 = goal
        return abs(x1 - x2) + abs(y1 - y2)
        
    def get_neighbors(self, node):
        x, y = node
        neighbors = []
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.rows and 0 <= ny < self.cols:
                if self.grid[nx][ny] == 0:
                    neighbors.append((nx, ny))
        return neighbors

    def solve_a_star(self, start, goal):
        open_set = []
        g_score = {start: 0}
        initial_h = self.get_manhattan_heuristic(start, goal)
        heapq.heappush(open_set, (initial_h, 0, start))
        came_from = {}
        
        while open_set:
            current_f, current_g, current_node = heapq.heappop(open_set)
            if current_node == goal:
                return self.reconstruct_path(came_from, current_node)
            if current_g > g_score.get(current_node, float('inf')):
                continue
            for neighbor in self.get_neighbors(current_node):
                tentative_g = current_g + 1
                if tentative_g < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current_node
                    g_score[neighbor] = tentative_g
                    h_score = self.get_manhattan_heuristic(neighbor, goal)
                    f_score = tentative_g + h_score
                    heapq.heappush(open_set, (f_score, tentative_g, neighbor))
        return None
        
    def reconstruct_path(self, came_from, current):
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path

def run_astar_search():
    example_grid = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]
    start_point = (0, 0)
    goal_point = (4, 4)
    
    # USE FORMATTERS HERE
    print_section_header("Problem 3: A* Path Finding (Heuristic)")
    solver = AStarSolver(example_grid)
    shortest_path = solver.solve_a_star(start_point, goal_point)
    
    print(f"Start Position Node: {start_point} | Target Destination: {goal_point}")
    print(f"Calculated Path List coordinates: {shortest_path}")
    print_astar_map(example_grid, path=shortest_path)

if __name__ == "__main__":
    run_astar_search()