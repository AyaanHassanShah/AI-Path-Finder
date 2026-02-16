# AI Pathfinder - Uninformed Search Algorithms Visualizer

An interactive visualization tool for uninformed search algorithms with dynamic obstacle handling and real-time GUI feedback.

## 📋 Overview

This project implements and visualizes three uninformed search algorithms:
- **Depth-Limited Search (DLS)**
- **Iterative Deepening Depth-First Search (IDDFS)**
- **Bidirectional Search**

The application features an interactive matplotlib-based GUI that allows users to watch algorithms explore the search space in real-time with dynamic obstacle spawning.

## ✨ Features

- **Interactive GUI Visualization**: Real-time visualization with pause/resume controls
- **Dynamic Obstacles**: Obstacles spawn during search execution
- **8-Directional Movement**: Support for all diagonal movements
- **Speed Control**: Adjust visualization speed on-the-fly
- **Algorithm Statistics**: Display nodes explored, path length, and execution time
- **Color-Coded Grid**: Easy-to-understand visual representation
- **User-Defined Configuration**: Customize grid size, start/target positions, and depth limits

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/AyaanHassanShah/AI_A1_22F_23F-0711.git
   cd AI_A1_22F_23F-0711
   ```

2. **Install dependencies**
   ```bash
   pip install -r Testing-&-Setup/Requirements.txt
   ```

## 📖 Usage

### Running the Application

```bash
python Main-Files/Main.py
```

### Using the Interface

1. **Select Algorithm**: Choose from DLS, IDDFS, or Bidirectional Search
2. **Configure Grid**: Set grid dimensions and obstacle density
3. **Set Positions**: Define start and target positions
4. **Set Parameters**: Configure depth limits (for DLS) or visualization speed
5. **Watch Visualization**: Observe the algorithm in action
6. **Control Playback**: Use Pause/Resume and speed adjustment buttons

### Example Session

```
Select Algorithm:
4. Depth-Limited Search (DLS)
5. Iterative Deepening DFS (IDDFS)
6. Bidirectional Search
0. Exit

Enter your choice: 5

Grid Configuration
Enter number of rows (5-30): 15
Enter number of columns (5-30): 15
Enter obstacle probability (0.0-0.5): 0.2

Enter start position (row col): 0 0
Enter target position (row col): 14 14

Visualization speed (0.01-1.0 seconds): 0.05
```

## 🎯 Algorithms

### 1. Depth-Limited Search (DLS)
- **Description**: Explores paths up to a specified depth limit
- **Time Complexity**: O(b^l) where b is branching factor, l is depth limit
- **Space Complexity**: O(bl)
- **Complete**: No (may miss solution beyond depth limit)
- **Optimal**: No

### 2. Iterative Deepening DFS (IDDFS)
- **Description**: Repeatedly applies DLS with increasing depth limits
- **Time Complexity**: O(b^d) where d is solution depth
- **Space Complexity**: O(bd)
- **Complete**: Yes (in finite spaces)
- **Optimal**: Yes (for uniform step costs)

### 3. Bidirectional Search
- **Description**: Searches simultaneously from start and target
- **Time Complexity**: O(b^(d/2))
- **Space Complexity**: O(b^(d/2))
- **Complete**: Yes
- **Optimal**: Yes (with appropriate strategy)

## 📊 Performance Comparison

| Algorithm | Time Complexity | Space Complexity | Memory Efficient | Optimal |
|-----------|----------------|------------------|------------------|---------|
| DLS | O(b^l) | O(bl) | ✅ | ❌ |
| IDDFS | O(b^d) | O(bd) | ✅ | ✅ |
| Bidirectional | O(b^(d/2)) | O(b^(d/2)) | ❌ | ✅ |

## 📁 Project Structure

```
AI-Path-Finder/
├── Main-Files/
│   ├── Main.py                 # Main application entry point
│   ├── Grid_Environment.py     # Grid management and obstacle handling
│   ├── Search_Algorithms.py    # Algorithm implementations
│   └── Visualiser.py          # GUI visualization components
├── Testing-&-Setup/
│   ├── Requirements.txt        # Project dependencies
│   └── Test_Algorithms.py      # Unit tests
├── GIT_COMMIT_GUIDE.md        # Git workflow guide
└── README.md                   # This file
```

## 🎨 Color Legend

- **White**: Empty cell
- **Dark Gray**: Obstacle
- **Blue**: Start position
- **Green**: Target position
- **Orange**: Frontier (being explored)
- **Light Blue**: Explored nodes
- **Yellow**: Final path

## 🛠️ Technical Details

### Grid Environment
- Support for 8-directional movement (including diagonals)
- Dynamic obstacle spawning with configurable probability
- Neighbor generation in clockwise order starting from top

### Movement Pattern
```
7  0  1
 ↖ ↑ ↗
6 ← • → 2
 ↙ ↓ ↘
5  4  3
```

### Visualization Features
- Real-time frontier and explored set updates
- Pause/Resume functionality
- Speed adjustment (Faster/Slower buttons)
- Algorithm statistics display
- Legend for easy interpretation

## 🐛 Troubleshooting

### Issue: Matplotlib window doesn't appear
**Solution**: Ensure you're not running in a headless environment. If using remote connection, enable X11 forwarding.

### Issue: "No path found" message
**Solution**: Try reducing obstacle density or increasing grid size. Some configurations may not have valid paths.

### Issue: Slow visualization
**Solution**: Use the "Faster" button or reduce grid size for better performance.

### Issue: Import errors
**Solution**: Ensure all dependencies are installed:
```bash
pip install -r Testing-&-Setup/Requirements.txt
```

## 📚 Dependencies

- **matplotlib** (>=3.5.0): GUI visualization
- **numpy** (>=1.21.0): Grid operations and array management

## 🤝 Contributing

This is an academic project for AI Assignment 1. For suggestions or improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

This project is created for educational purposes as part of an AI course assignment.

## 👤 Author

**Ayaan Hassan**
- Student ID: 23F-0711
- GitHub: [@AyaanHassanShah](https://github.com/AyaanHassanShah)
- Email: ayaanshah0711@gmail.com

## 🙏 Acknowledgments

- Course: Artificial Intelligence
- Assignment: AI Assignment 1 - Uninformed Search Algorithms
- Semester: Spring 2026

## 📞 Support

For questions or issues:
- Create an issue in the repository
- Contact via email: ayaanshah0711@gmail.com

---

**Note**: This project demonstrates uninformed search algorithms with interactive visualization. It's designed for educational purposes to understand algorithm behavior and performance characteristics.
