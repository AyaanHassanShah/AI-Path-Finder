"""
Grid Environment Module
Handles grid creation, obstacles, and dynamic obstacle spawning
"""

import random
import numpy as np

class GridEnvironment:
    def __init__(self, rows=10, cols=10, obstacle_probability=0.15, dynamic_obstacle_prob=0.02):
        """
        Initialize grid environment
        
        Args:
            rows: Number of rows in grid
            cols: Number of columns in grid
            obstacle_probability: Probability of static obstacles
            dynamic_obstacle_prob: Probability of dynamic obstacles spawning per step
        """
        self.rows = rows
        self.cols = cols
        self.dynamic_obstacle_prob = dynamic_obstacle_prob
        
        # 0 = empty, 1 = obstacle, 2 = start, 3 = target
        self.grid = np.zeros((rows, cols), dtype=int)
        
        # Add static obstacles
        self._generate_obstacles(obstacle_probability)
        
        # Start and target positions
        self.start = None
        self.target = None
        
    def _generate_obstacles(self, probability):
        """Generate random static obstacles"""
        for i in range(self.rows):
            for j in range(self.cols):
                if random.random() < probability:
                    self.grid[i][j] = 1
                    
    def set_start(self, row, col):
        """Set start position"""
        if self.is_valid(row, col):
            self.grid[row][col] = 2
            self.start = (row, col)
            
    def set_target(self, row, col):
        """Set target position"""
        if self.is_valid(row, col):
            self.grid[row][col] = 3
            self.target = (row, col)
            
    def is_valid(self, row, col):
        """Check if position is within grid bounds"""
        return 0 <= row < self.rows and 0 <= col < self.cols
    
    def is_walkable(self, row, col):
        """Check if position is walkable (not obstacle)"""
        if not self.is_valid(row, col):
            return False
        return self.grid[row][col] != 1
    
    def spawn_dynamic_obstacle(self, exclude_positions=None):
        """
        Randomly spawn a dynamic obstacle
        
        Args:
            exclude_positions: List of positions to exclude from obstacle spawn
            
        Returns:
            Tuple (row, col) if obstacle spawned, None otherwise
        """
        if random.random() < self.dynamic_obstacle_prob:
            # Find empty positions
            empty_positions = []
            for i in range(self.rows):
                for j in range(self.cols):
                    pos = (i, j)
                    if self.grid[i][j] == 0:
                        if exclude_positions is None or pos not in exclude_positions:
                            empty_positions.append(pos)
            
            if empty_positions:
                obstacle_pos = random.choice(empty_positions)
                self.grid[obstacle_pos[0]][obstacle_pos[1]] = 1
                return obstacle_pos
        return None
    
    def get_neighbors(self, row, col):
        """
        Get valid neighbors in clockwise order with all diagonals
        Order: Up, Right, Down, Bottom-Right, Left, Top-Left, Top-Right, Bottom-Left
        """
        # All 8 directions including all diagonals
        directions = [
            (-1, 0),   # Up
            (0, 1),    # Right
            (1, 0),    # Down
            (1, 1),    # Bottom-Right (diagonal)
            (0, -1),   # Left
            (-1, -1),  # Top-Left (diagonal)
            (-1, 1),   # Top-Right (diagonal)
            (1, -1)    # Bottom-Left (diagonal)
        ]
        
        neighbors = []
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if self.is_walkable(new_row, new_col):
                neighbors.append((new_row, new_col))
        
        return neighbors
    
    def clear_cell(self, row, col):
        """Clear a cell (set to empty)"""
        if self.is_valid(row, col):
            self.grid[row][col] = 0
            
    def reset(self):
        """Reset grid to initial state"""
        self.grid = np.zeros((self.rows, self.cols), dtype=int)
        self._generate_obstacles(0.15)
        if self.start:
            self.set_start(self.start[0], self.start[1])
        if self.target:
            self.set_target(self.target[0], self.target[1])
