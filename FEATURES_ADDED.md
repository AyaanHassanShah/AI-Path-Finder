# New Features Added

## 1. Additional Search Algorithms 🔍
- **BFS (Breadth-First Search)**: Explores nodes level by level, guarantees shortest path
- **DFS (Depth-First Search)**: Explores as deep as possible before backtracking
- **UCS (Uniform Cost Search)**: Finds optimal path considering movement costs (diagonal=1.414, straight=1.0)

### Algorithm Details:
- **BFS**: Complete and optimal for unweighted graphs, systematic exploration
- **DFS**: Memory efficient, explores depth-first with backtracking
- **UCS**: Cost-aware pathfinding with priority queue, optimal for weighted graphs
- All three algorithms respect stop flag and speed control
- Real-time visualization of frontier and explored nodes
- Dynamic obstacle handling during search

## 2. Speed Control Slider ⚡
- **Location**: Configuration panel in the GUI (right side)
- **Functionality**: Adjusts visualization speed in real-time
- **Range**: 0.001s (Fast) to 0.5s (Slow) per step
- **Default**: 0.05s per step
- **Usage**: Drag the slider left for faster animation, right for slower animation
- **Effect**: Changes are applied immediately, even during algorithm execution

## 3. Stop/Halt Button 🛑
- **Location**: Configuration panel, between "Start" and "Reset" buttons
- **Color**: Orange (hover: dark orange)
- **Functionality**: Stops the currently running algorithm at any time
- **Behavior**:
  - Enabled only when an algorithm is running
  - Gracefully terminates the search process
  - Shows "Stopped by user" message in the visualization
  - Returns control to the user immediately

## Implementation Details

### Modified Files:
1. **Visualiser.py**:
   - Added `Slider` widget for speed control
   - Added Stop button to configuration panel
   - Added `stop_flag` state variable
   - Modified `MainAreaVisualizer` to check stop flag before each update
   - Added `stop_flag_callback` to communicate stop state to algorithms
   - Updated algorithm selection to include BFS, DFS, and UCS
   - Reorganized UI layout to accommodate 6 algorithms

2. **Search_Algorithms.py**:
   - Added `bfs()` method for Breadth-First Search
   - Added `dfs()` method for Depth-First Search
   - Added `ucs()` method for Uniform Cost Search with cost calculation
   - Updated all algorithms to check stop flag
   - All algorithms now gracefully exit when stop flag is detected
   -Algorithm Selection:
1. Launch the GUI application
2. Choose from 6 algorithms in the configuration panel:
   - **BFS**: Best for shortest path in unweighted graphs
   - **DFS**: Best for memory-constrained environments
   - **UCS**: Best for weighted pathfinding (considers diagonal costs)
   - **DLS**: Depth-Limited Search with configurable depth
   - **IDDFS**: Iterative Deepening DFS
   - **Bidirectional**: Searches from both start and goal simultaneously
BFS, DFS, UCS, 
###  Added heapq import for UCS priority queue

## How to Use

### Speed Control:
1. Launch the GUI application
2. Look for "Visualization Speed" slider in the configuration panel
3. Adjust the slider:
   - Move LEFT for FASTER animation
   - Move RIGHT for SLOWER animation
4. The speed updates in real-time, even during execution

### Halt Functionality:
1. Start any algorithm (DLS, IDDFS, or Bidirectional)
2. Click the orange "Stop" button at any time
3. The algorithm will halt gracefully
4. YoMore Algorithm Options**: Now includes 6 different search algorithms (BFS, DFS, UCS, DLS, IDDFS, Bidirectional)
2. **Better Control**: Users can now control visualization speed on-the-fly
3. **Time Saving**: Stop long-running algorithms without closing the application
4. **Experimentation**: Easily try different parameters without waiting for completion
5. **Learning**: Adjust speed to better understand algorithm behavior at different stages
6. **Cost-Aware Search**: UCS considers movement costs for more realistic pathfinding

## Technical Notes

- **Thread-Safe**: Stop flag is checked at safe points in algorithm execution
- **Clean Exit**: Algorithms properly clean up and return when stopped
- **Visual Feedback**: Button states change to indicate current execution status
- **No Blocking**: UI remains responsive during algorithm execution

## Benefits

1. **Better Control**: Users can now control visualization speed on-the-fly
2. **Time Saving**: Stop long-running algorithms without closing the application
3. **Experimentation**: Easily try different parameters without waiting for completion
4. **Learning**: Adjust speed to better understand algorithm behavior at different stages
