"""
Search Algorithms Module
Implements Depth-Limited Search, Iterative Deepening DFS, and Bidirectional Search
"""

from collections import deque

class SearchAlgorithms:
    def __init__(self, grid_env):
        """
        Initialize search algorithms
        
        Args:
            grid_env: GridEnvironment instance
        """
        self.grid_env = grid_env
        self.frontier_history = []
        self.explored_history = []
        self.path = []
        self.dynamic_obstacles = []
        
    def depth_limited_search(self, start, target, limit, visualizer=None):
        """
        Depth-Limited Search (DLS)
        
        Args:
            start: Start position (row, col)
            target: Target position (row, col)
            limit: Depth limit
            visualizer: Visualizer instance for GUI updates
            
        Returns:
            List of positions representing path, or None if not found
        """
        self.frontier_history = []
        self.explored_history = []
        self.path = []
        self.dynamic_obstacles = []
        
        def dls_recursive(node, depth, path, explored):
            """Recursive DLS helper"""
            # Check for stop flag
            if visualizer and hasattr(visualizer, 'stop_flag_callback'):
                if visualizer.stop_flag_callback and visualizer.stop_flag_callback():
                    return 'STOPPED'
            
            if depth > limit:
                return None
            
            if node == target:
                return path
            
            explored.add(node)
            self.explored_history.append(node)
            
            # Visualization update
            if visualizer:
                self.frontier_history.append([node])
                visualizer.update(
                    frontier=[node],
                    explored=list(explored),
                    path=[],
                    algorithm_name="Depth-Limited Search (DLS)",
                    depth_info=f"Current Depth: {depth}/{limit}"
                )
                
                # Check for dynamic obstacles
                obstacle = self.grid_env.spawn_dynamic_obstacle(exclude_positions=[start, target])
                if obstacle:
                    self.dynamic_obstacles.append(obstacle)
                    # If obstacle blocks the path, need to handle it
                    if obstacle in path:
                        return None
            
            # Get neighbors
            neighbors = self.grid_env.get_neighbors(node[0], node[1])
            
            for neighbor in neighbors:
                if neighbor not in explored:
                    new_path = path + [neighbor]
                    result = dls_recursive(neighbor, depth + 1, new_path, explored)
                    if result == 'STOPPED':
                        return 'STOPPED'
                    if result is not None:
                        return result
            
            return None
        
        explored = set()
        result = dls_recursive(start, 0, [start], explored)
        
        # Check if stopped
        if result == 'STOPPED':
            if visualizer:
                visualizer.update(
                    frontier=[],
                    explored=list(explored),
                    path=[],
                    algorithm_name="Depth-Limited Search (DLS)",
                    depth_info="Stopped by user"
                )
            return None
        
        if result:
            self.path = result
            if visualizer:
                visualizer.update(
                    frontier=[],
                    explored=list(explored),
                    path=result,
                    algorithm_name="Depth-Limited Search (DLS)",
                    depth_info=f"Path Found! Length: {len(result)}"
                )
        
        return result
    
    def iterative_deepening_dfs(self, start, target, max_depth=50, visualizer=None):
        """
        Iterative Deepening Depth-First Search (IDDFS)
        
        Args:
            start: Start position (row, col)
            target: Target position (row, col)
            max_depth: Maximum depth to search
            visualizer: Visualizer instance for GUI updates
            
        Returns:
            List of positions representing path, or None if not found
        """
        self.frontier_history = []
        self.explored_history = []
        self.path = []
        self.dynamic_obstacles = []
        
        for depth_limit in range(max_depth):
            # Check for stop flag before each iteration
            if visualizer and hasattr(visualizer, 'stop_flag_callback'):
                if visualizer.stop_flag_callback and visualizer.stop_flag_callback():
                    if visualizer:
                        visualizer.update(
                            frontier=[],
                            explored=self.explored_history,
                            path=[],
                            algorithm_name="Iterative Deepening DFS (IDDFS)",
                            depth_info="Stopped by user"
                        )
                    return None
            
            result = self.depth_limited_search(start, target, depth_limit, visualizer)
            
            if result is not None:
                self.path = result
                if visualizer:
                    visualizer.update(
                        frontier=[],
                        explored=self.explored_history,
                        path=result,
                        algorithm_name="Iterative Deepening DFS (IDDFS)",
                        depth_info=f"Found at depth {depth_limit}! Path length: {len(result)}"
                    )
                return result
            
            # Update visualization between depth iterations
            if visualizer:
                visualizer.update(
                    frontier=[],
                    explored=self.explored_history,
                    path=[],
                    algorithm_name="Iterative Deepening DFS (IDDFS)",
                    depth_info=f"Trying depth limit: {depth_limit + 1}"
                )
        
        return None
    
    def bidirectional_search(self, start, target, visualizer=None):
        """
        Bidirectional Search - searches from both start and target simultaneously
        
        Args:
            start: Start position (row, col)
            target: Target position (row, col)
            visualizer: Visualizer instance for GUI updates
            
        Returns:
            List of positions representing path, or None if not found
        """
        self.frontier_history = []
        self.explored_history = []
        self.path = []
        self.dynamic_obstacles = []
        
        # Forward search from start
        frontier_forward = deque([start])
        explored_forward = {start: None}
        
        # Backward search from target
        frontier_backward = deque([target])
        explored_backward = {target: None}
        
        meeting_point = None
        
        while frontier_forward and frontier_backward:
            # Check for stop flag
            if visualizer and hasattr(visualizer, 'stop_flag_callback'):
                if visualizer.stop_flag_callback and visualizer.stop_flag_callback():
                    if visualizer:
                        visualizer.update(
                            frontier=[],
                            explored=self.explored_history,
                            path=[],
                            algorithm_name="Bidirectional Search",
                            depth_info="Stopped by user"
                        )
                    return None
            
            # Forward step
            if frontier_forward:
                current_forward = frontier_forward.popleft()
                
                # Check if we met the backward search
                if current_forward in explored_backward:
                    meeting_point = current_forward
                    break
                
                # Explore neighbors
                neighbors = self.grid_env.get_neighbors(current_forward[0], current_forward[1])
                for neighbor in neighbors:
                    if neighbor not in explored_forward:
                        frontier_forward.append(neighbor)
                        explored_forward[neighbor] = current_forward
                
                # Visualization
                if visualizer:
                    self.frontier_history.append(list(frontier_forward) + list(frontier_backward))
                    self.explored_history = list(explored_forward.keys()) + list(explored_backward.keys())
                    
                    visualizer.update(
                        frontier=list(frontier_forward) + list(frontier_backward),
                        explored=self.explored_history,
                        path=[],
                        algorithm_name="Bidirectional Search",
                        depth_info=f"Forward: {len(explored_forward)} | Backward: {len(explored_backward)}"
                    )
                    
                    # Dynamic obstacles
                    obstacle = self.grid_env.spawn_dynamic_obstacle(
                        exclude_positions=[start, target] + list(frontier_forward) + list(frontier_backward)
                    )
                    if obstacle:
                        self.dynamic_obstacles.append(obstacle)
            
            # Backward step
            if frontier_backward:
                current_backward = frontier_backward.popleft()
                
                # Check if we met the forward search
                if current_backward in explored_forward:
                    meeting_point = current_backward
                    break
                
                # Explore neighbors
                neighbors = self.grid_env.get_neighbors(current_backward[0], current_backward[1])
                for neighbor in neighbors:
                    if neighbor not in explored_backward:
                        frontier_backward.append(neighbor)
                        explored_backward[neighbor] = current_backward
                
                # Visualization
                if visualizer:
                    self.frontier_history.append(list(frontier_forward) + list(frontier_backward))
                    self.explored_history = list(explored_forward.keys()) + list(explored_backward.keys())
                    
                    visualizer.update(
                        frontier=list(frontier_forward) + list(frontier_backward),
                        explored=self.explored_history,
                        path=[],
                        algorithm_name="Bidirectional Search",
                        depth_info=f"Forward: {len(explored_forward)} | Backward: {len(explored_backward)}"
                    )
        
        # Reconstruct path if meeting point found
        if meeting_point:
            # Build forward path
            forward_path = []
            node = meeting_point
            while node is not None:
                forward_path.append(node)
                node = explored_forward[node]
            forward_path.reverse()
            
            # Build backward path
            backward_path = []
            node = explored_backward[meeting_point]
            while node is not None:
                backward_path.append(node)
                node = explored_backward[node]
            
            # Combine paths
            self.path = forward_path + backward_path
            
            if visualizer:
                visualizer.update(
                    frontier=[],
                    explored=self.explored_history,
                    path=self.path,
                    algorithm_name="Bidirectional Search",
                    depth_info=f"Paths met! Total length: {len(self.path)}"
                )
            
            return self.path
        
        return None
    
    def reconstruct_path(self, came_from, start, target):
        """
        Reconstruct path from came_from dictionary
        
        Args:
            came_from: Dictionary mapping node -> parent node
            start: Start position
            target: Target position
            
        Returns:
            List of positions representing path
        """
        path = []
        current = target
        
        while current is not None:
            path.append(current)
            current = came_from.get(current)
        
        path.reverse()
        return path
