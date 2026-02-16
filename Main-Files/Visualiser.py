"""
Visualizer Module
Interactive matplotlib-based GUI for pathfinding visualization
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np
import time

class PathfindingVisualizer:
    def __init__(self, grid_env, delay=0.05):
        """
        Initialize visualizer
        
        Args:
            grid_env: GridEnvironment instance
            delay: Delay between visualization steps (seconds)
        """
        self.grid_env = grid_env
        self.delay = delay
        
        # Color scheme
        self.colors = {
            'empty': '#FFFFFF',      # White
            'obstacle': '#2C3E50',   # Dark gray
            'start': '#3498DB',      # Blue
            'target': '#2ECC71',     # Green
            'frontier': '#F39C12',   # Orange
            'explored': '#E74C3C',   # Red
            'path': '#9B59B6',       # Purple
            'dynamic_obstacle': '#E67E22'  # Dark orange
        }
        
        # Setup figure
        self.fig, self.ax = plt.subplots(figsize=(10, 10))
        self.fig.canvas.manager.set_window_title("GOOD PERFORMANCE TIME APP")
        
        # Initialize grid display
        self.setup_grid()
        
        plt.ion()  # Interactive mode
        plt.show()
        
    def setup_grid(self):
        """Setup initial grid display"""
        self.ax.clear()
        self.ax.set_xlim(-0.5, self.grid_env.cols - 0.5)
        self.ax.set_ylim(-0.5, self.grid_env.rows - 0.5)
        self.ax.set_aspect('equal')
        self.ax.invert_yaxis()  # Invert y-axis so (0,0) is top-left
        
        # Grid lines
        for i in range(self.grid_env.rows + 1):
            self.ax.axhline(y=i - 0.5, color='gray', linewidth=0.5, alpha=0.3)
        for j in range(self.grid_env.cols + 1):
            self.ax.axvline(x=j - 0.5, color='gray', linewidth=0.5, alpha=0.3)
        
        # Remove tick labels
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        
        # Title
        self.ax.set_title("GOOD PERFORMANCE TIME APP", fontsize=16, fontweight='bold', pad=20)
        
    def draw_cell(self, row, col, color, alpha=1.0):
        """Draw a colored cell at specified position"""
        rect = patches.Rectangle(
            (col - 0.5, row - 0.5),
            1, 1,
            linewidth=0,
            edgecolor='none',
            facecolor=color,
            alpha=alpha
        )
        self.ax.add_patch(rect)
        
    def draw_circle(self, row, col, color, size=0.3):
        """Draw a circle marker at specified position"""
        circle = patches.Circle(
            (col, row),
            size,
            color=color,
            zorder=10
        )
        self.ax.add_patch(circle)
        
    def update(self, frontier, explored, path, algorithm_name="Search", depth_info=""):
        """
        Update visualization
        
        Args:
            frontier: List of positions in frontier
            explored: List of explored positions
            path: List of positions in final path
            algorithm_name: Name of algorithm being visualized
            depth_info: Additional information to display
        """
        self.setup_grid()
        
        # Draw static obstacles
        for i in range(self.grid_env.rows):
            for j in range(self.grid_env.cols):
                if self.grid_env.grid[i][j] == 1:
                    self.draw_cell(i, j, self.colors['obstacle'])
        
        # Draw explored nodes
        for pos in explored:
            if pos != self.grid_env.start and pos != self.grid_env.target:
                self.draw_cell(pos[0], pos[1], self.colors['explored'], alpha=0.6)
        
        # Draw frontier nodes
        for pos in frontier:
            if pos != self.grid_env.start and pos != self.grid_env.target:
                self.draw_cell(pos[0], pos[1], self.colors['frontier'], alpha=0.8)
        
        # Draw path
        for i, pos in enumerate(path):
            if pos != self.grid_env.start and pos != self.grid_env.target:
                self.draw_cell(pos[0], pos[1], self.colors['path'], alpha=0.9)
                # Add path numbers
                self.ax.text(pos[1], pos[0], str(i), ha='center', va='center',
                           fontsize=8, color='white', fontweight='bold')
        
        # Draw start position
        if self.grid_env.start:
            self.draw_cell(self.grid_env.start[0], self.grid_env.start[1], 
                          self.colors['start'])
            self.ax.text(self.grid_env.start[1], self.grid_env.start[0], 'S',
                       ha='center', va='center', fontsize=14, color='white', fontweight='bold')
        
        # Draw target position
        if self.grid_env.target:
            self.draw_cell(self.grid_env.target[0], self.grid_env.target[1],
                          self.colors['target'])
            self.ax.text(self.grid_env.target[1], self.grid_env.target[0], 'T',
                       ha='center', va='center', fontsize=14, color='white', fontweight='bold')
        
        # Add legend
        legend_elements = [
            patches.Patch(facecolor=self.colors['start'], label='Start (S)'),
            patches.Patch(facecolor=self.colors['target'], label='Target (T)'),
            patches.Patch(facecolor=self.colors['obstacle'], label='Obstacle'),
            patches.Patch(facecolor=self.colors['frontier'], label='Frontier'),
            patches.Patch(facecolor=self.colors['explored'], label='Explored'),
            patches.Patch(facecolor=self.colors['path'], label='Path')
        ]
        self.ax.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(1.02, 1),
                      fontsize=9, framealpha=0.9)
        
        # Add algorithm info
        info_text = f"Algorithm: {algorithm_name}\n{depth_info}"
        info_text += f"\nExplored: {len(explored)} nodes"
        if path:
            info_text += f"\nPath Length: {len(path)}"
        
        self.ax.text(0.02, 0.98, info_text,
                    transform=self.ax.transAxes,
                    fontsize=10,
                    verticalalignment='top',
                    bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        # Update display
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()
        time.sleep(self.delay)
        
    def show_final_result(self, path, algorithm_name, stats):
        """
        Show final result with statistics
        
        Args:
            path: Final path
            algorithm_name: Name of algorithm
            stats: Dictionary with statistics
        """
        self.update(
            frontier=[],
            explored=stats.get('explored', []),
            path=path if path else [],
            algorithm_name=algorithm_name,
            depth_info=f"Completed! {stats.get('info', '')}"
        )
        
        # Add completion message
        if path:
            message = f"✓ Path Found!\nLength: {len(path)} steps"
            color = 'green'
        else:
            message = "✗ No Path Found!"
            color = 'red'
        
        self.ax.text(0.5, 0.5, message,
                    transform=self.ax.transAxes,
                    fontsize=20,
                    fontweight='bold',
                    ha='center',
                    va='center',
                    color=color,
                    bbox=dict(boxstyle='round', facecolor='white', alpha=0.9, edgecolor=color, linewidth=3))
        
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()
        
    def close(self):
        """Close the visualization window"""
        plt.close(self.fig)


class InteractiveVisualizer(PathfindingVisualizer):
    """Enhanced visualizer with interactive features"""
    
    def __init__(self, grid_env, delay=0.05):
        super().__init__(grid_env, delay)
        
        # Add buttons for interaction
        self.setup_buttons()
        
    def setup_buttons(self):
        """Setup interactive buttons"""
        from matplotlib.widgets import Button
        
        # Pause/Resume button
        ax_pause = plt.axes([0.7, 0.02, 0.1, 0.04])
        self.btn_pause = Button(ax_pause, 'Pause')
        self.paused = False
        
        def toggle_pause(event):
            self.paused = not self.paused
            self.btn_pause.label.set_text('Resume' if self.paused else 'Pause')
        
        self.btn_pause.on_clicked(toggle_pause)
        
        # Speed control
        ax_faster = plt.axes([0.82, 0.02, 0.08, 0.04])
        self.btn_faster = Button(ax_faster, 'Faster')
        
        def make_faster(event):
            self.delay = max(0.001, self.delay * 0.5)
            print(f"Speed increased! Delay: {self.delay:.3f}s")
        
        self.btn_faster.on_clicked(make_faster)
        
        ax_slower = plt.axes([0.6, 0.02, 0.08, 0.04])
        self.btn_slower = Button(ax_slower, 'Slower')
        
        def make_slower(event):
            self.delay = min(1.0, self.delay * 2)
            print(f"Speed decreased! Delay: {self.delay:.3f}s")
        
        self.btn_slower.on_clicked(make_slower)
        
    def update(self, frontier, explored, path, algorithm_name="Search", depth_info=""):
        """Override update to respect pause state"""
        while self.paused:
            plt.pause(0.1)
        
        super().update(frontier, explored, path, algorithm_name, depth_info)
