# Git Commit Strategy Guide
# AI Pathfinder - Step-by-Step Commit Instructions

This guide will help you create a proper commit history for your project.
Follow these steps in order to build a professional commit history.

## Prerequisites
1. Create a GitHub account (if you don't have one)
2. Install Git on your computer
3. Configure Git with your name and email:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

## Step 1: Create GitHub Repository
1. Go to GitHub.com and login
2. Click "New Repository"
3. Name: AI_A1_22F_XXXX (replace XXXX with your student ID)
4. Description: "AI Assignment 1 - Uninformed Search Algorithms with GUI Visualization"
5. Make it Public
6. DON'T initialize with README (we'll add it)
7. Click "Create Repository"

## Step 2: Initialize Local Repository
```bash
cd ai_pathfinder
git init
git remote add origin https://github.com/YOUR_USERNAME/AI_A1_22F_XXXX.git
```

## Step 3: Commit Files Step-by-Step

### Commit 1: Project Structure and Environment Setup
```bash
git add requirements.txt
git commit -m "feat: Add project dependencies and requirements

- Add matplotlib for GUI visualization
- Add numpy for array operations
- Set minimum Python version to 3.8"
```

### Commit 2: Grid Environment Implementation
```bash
git add grid_environment.py
git commit -m "feat: Implement grid environment with static obstacles

- Create GridEnvironment class for grid management
- Add support for 6-directional movement (specific diagonals)
- Implement static obstacle generation
- Add neighbor generation following strict clockwise order
- Include validation for walkable cells"
```

### Commit 3: Search Algorithms - DLS
```bash
git add search_algorithms.py
git commit -m "feat: Implement Depth-Limited Search (DLS) algorithm

- Add recursive DLS implementation
- Support depth limiting to prevent infinite search
- Integrate visualization updates during search
- Track frontier and explored nodes history
- Handle stop flag for user interruption"
```

### Commit 4: Search Algorithms - IDDFS
```bash
git add search_algorithms.py
git commit -m "feat: Implement Iterative Deepening DFS (IDDFS)

- Add IDDFS algorithm using iterative depth limits
- Reuse DLS implementation for each depth iteration
- Provide optimal solution guarantee
- Display depth progression during search
- Memory efficient compared to BFS"
```

### Commit 5: Search Algorithms - Bidirectional Search
```bash
git add search_algorithms.py
git commit -m "feat: Implement Bidirectional Search algorithm

- Add simultaneous forward and backward search
- Implement meeting point detection
- Path reconstruction from both directions
- Significantly reduce search space (O(b^(d/2)))
- Track both frontier sets for visualization"
```

### Commit 6: Basic Visualization
```bash
git add visualizer.py
git commit -m "feat: Add matplotlib-based GUI visualization

- Create PathfindingVisualizer class
- Implement color-coded grid display
- Add legend for easy interpretation
- Support step-by-step animation with configurable delay
- Display algorithm statistics in real-time"
```

### Commit 7: Interactive Features
```bash
git add visualizer.py
git commit -m "feat: Add interactive controls to visualizer

- Implement InteractiveVisualizer with buttons
- Add Pause/Resume functionality
- Add speed control (Faster/Slower buttons)
- Enhance user experience during visualization
- Support dynamic speed adjustment"
```

### Commit 8: Main Application
```bash
git add main.py
git commit -m "feat: Create main application with interactive menu

- Build user-friendly CLI menu system
- Add algorithm selection interface
- Implement grid configuration options
- Add start/target position setup
- Include visualization speed control
- Display ASCII banner and results"
```

### Commit 9: Documentation
```bash
git add README.md
git commit -m "docs: Add comprehensive README documentation

- Include installation instructions
- Add usage examples and screenshots
- Document all three algorithms with complexity analysis
- Provide project structure overview
- Add troubleshooting section and FAQ
- Include algorithm comparison table"
```

### Commit 10: Testing and Bug Fixes (after testing)
```bash
git add .
git commit -m "fix: Resolve visualization timing and edge cases

- Fix pause button state management
- Handle edge case when no path exists
- Optimize visualization refresh rate
- Add error handling for invalid inputs
- Improve algorithm termination handling"
```

### Commit 11: Performance Optimization
```bash
git add .
git commit -m "perf: Optimize algorithm performance and memory usage

- Reduce redundant neighbor calculations
- Optimize explored set lookups
- Improve visualization update efficiency
- Add caching for frequently accessed data
- Reduce memory footprint for large grids"
```

### Commit 12: Final Polish
```bash
git add .
git commit -m "style: Final code cleanup and formatting

- Add comprehensive code comments
- Improve variable naming for clarity
- Format code according to PEP 8 standards
- Remove debug print statements
- Add type hints for better code documentation"
```

## Step 4: Push to GitHub
```bash
git branch -M main
git push -u origin main
```

## Step 5: Verify on GitHub
1. Go to your repository on GitHub
2. Check that all files are present
3. Verify commit history shows all commits
4. Ensure README displays properly

## Additional Tips

### If you make mistakes:
```bash
# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1

# Amend last commit message
git commit --amend -m "New commit message"
```

### If you want to add more commits later:
```bash
# After making changes
git add <files>
git commit -m "commit message"
git push origin main
```

### Creating meaningful commits:
- Use present tense ("Add feature" not "Added feature")
- Start with a verb (feat, fix, docs, style, refactor, test, chore)
- Be specific about what changed
- Explain WHY if the change is complex

### Commit Message Prefixes:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code formatting (no logic change)
- `refactor:` Code restructuring
- `perf:` Performance improvement
- `test:` Adding tests
- `chore:` Maintenance tasks

## Example Complete Workflow
```bash
# 1. Initialize
cd ai_pathfinder
git init
git remote add origin https://github.com/YOUR_USERNAME/AI_A1_22F_XXXX.git

# 2. Add all commits following the steps above
git add requirements.txt
git commit -m "feat: Add project dependencies and requirements..."

# ... (continue with all commits) ...

# 3. Push everything
git branch -M main
git push -u origin main

# 4. Verify on GitHub
# Open browser and check your repository
```

## Troubleshooting

### Authentication Issues:
If GitHub asks for authentication:
1. Use Personal Access Token (recommended)
2. Generate at: Settings → Developer Settings → Personal Access Tokens
3. Use token instead of password

### Remote Already Exists:
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/AI_A1_22F_XXXX.git
```

### Forgot to add a file:
```bash
git add forgotten_file.py
git commit --amend --no-edit
git push origin main --force  # Be careful with force push!
```

## Final Checklist
- [ ] All 12+ commits pushed to GitHub
- [ ] README displays correctly on GitHub
- [ ] Repository is public
- [ ] Repository name follows format: AI_A1_22F_XXXX
- [ ] All code files present
- [ ] Commit history looks professional
- [ ] No sensitive information in commits

Good luck with your assignment! 🚀
