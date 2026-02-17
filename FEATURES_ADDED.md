# New Features Added

## 1. Speed Control Slider ⚡
- **Location**: Configuration panel in the GUI (right side)
- **Functionality**: Adjusts visualization speed in real-time
- **Range**: 0.001s (Fast) to 0.5s (Slow) per step
- **Default**: 0.05s per step
- **Usage**: Drag the slider left for faster animation, right for slower animation
- **Effect**: Changes are applied immediately, even during algorithm execution

## 2. Stop/Halt Button 🛑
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

2. **Search_Algorithms.py**:
   - Updated `depth_limited_search()` to check stop flag in recursive calls
   - Updated `iterative_deepening_dfs()` to check stop flag between depth iterations
   - Updated `bidirectional_search()` to check stop flag in main loop
   - All algorithms now gracefully exit when stop flag is detected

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
4. You can then:
   - Adjust parameters
   - Try a different algorithm
   - Reset the visualization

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
