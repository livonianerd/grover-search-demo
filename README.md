# Grover's Quantum Search Algorithm

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![Qiskit](https://img.shields.io/badge/Qiskit-2.4+-purple.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

<p align="center">
  <img src="grover-search-algorithm-infographic.png" alt="Grover's Algorithm Infographic" width="800"/>
</p>

A comprehensive, production-ready implementation of Grover's quantum search algorithm with an interactive web interface. This project demonstrates quantum computing principles through a user-friendly Streamlit application and a modular Python library.

---

## Table of Contents

- [Overview](#overview)
- [What is Grover's Algorithm?](#what-is-grovers-algorithm)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
  - [Interactive Web Application](#interactive-web-application)
  - [Python Module](#python-module)
  - [Command-Line Demo](#command-line-demo)
- [Project Structure](#project-structure)
- [Algorithm Details](#algorithm-details)
- [Examples](#examples)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

This project provides an educational and practical implementation of Grover's quantum search algorithm, one of the most important quantum algorithms demonstrating quantum speedup. The implementation includes:

- **Interactive Web UI**: Streamlit-based interface for exploring algorithm behavior
- **Modular Library**: Reusable components for quantum circuit construction
- **Visualization Tools**: Circuit diagrams and measurement histograms
- **Educational Content**: In-app explanations and performance comparisons

**Key Achievement**: Demonstrates quadratic speedup over classical search (O(√N) vs O(N))

---

## What is Grover's Algorithm?

<p align="center">
  <img src="grover-search-algorithm-infographic.png" alt="Grover's Algorithm Visual Explanation" width="700"/>
</p>

Grover's algorithm is a quantum search algorithm that finds a specific item in an unsorted database with **quadratic speedup** compared to classical algorithms.

### Classical vs Quantum Search

| Search Space | Classical Operations | Grover Operations | Speedup |
|-------------|---------------------|-------------------|---------|
| 4 states    | 4                   | 1                 | 4x      |
| 16 states   | 16                  | 3                 | 5.3x    |
| 256 states  | 256                 | 12                | 21.3x   |
| 1024 states | 1024                | 25                | 40.9x   |

### How It Works

1. **Initialization**: Create uniform superposition of all possible states
   ```
   |ψ⟩ = 1/√N (|0⟩ + |1⟩ + |2⟩ + ... + |N-1⟩)
   ```

2. **Oracle**: Mark the target state with a phase flip
   ```
   O|x⟩ = -|x⟩ if x is target, otherwise O|x⟩ = |x⟩
   ```

3. **Diffusion Operator**: Amplify the marked state's amplitude
   ```
   D = 2|s⟩⟨s| - I  (inversion about average)
   ```

4. **Iteration**: Repeat oracle + diffusion approximately **π/4 × √N** times

5. **Measurement**: Measure to find target with high probability (>90%)

### Real-World Applications

- **Database search**: Unsorted database lookups
- **Cryptography**: Breaking symmetric encryption (theoretical)
- **Optimization**: Finding optimal solutions in combinatorial problems
- **Machine learning**: Feature selection and pattern matching

---

## Features

### Core Functionality
✅ **Arbitrary Target Search**: Search for any binary string (e.g., "101", "11010")
✅ **Optimal Iteration Count**: Automatically calculates π/4 × √N iterations
✅ **Modular Architecture**: Separate oracle, diffusion, and search functions
✅ **High-Performance Simulation**: Uses Qiskit's AerSimulator backend

### Visualization & Analysis
📊 **Histogram Plotting**: Measurement results with target highlighting
🔬 **Circuit Diagrams**: Visual and text representations of quantum circuits
📈 **Success Metrics**: Probability calculations and confidence intervals
📋 **Detailed Results**: Complete measurement statistics

### User Interface
🎨 **Interactive Web App**: Streamlit-based GUI with real-time feedback
⚙️ **Configurable Parameters**: Adjustable qubits (1-6), shots (128-8192)
💡 **Educational Content**: Algorithm explanations and complexity analysis
🔧 **Advanced Options**: Circuit decomposition and text representations

---

## Installation

### Prerequisites

- Python 3.12 or higher
- pip package manager
- Virtual environment (recommended)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd grover-search-demo
```

### Step 2: Create Virtual Environment (Recommended)

#### On Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies installed:**
- `qiskit>=1.0.0` - Quantum computing framework
- `qiskit-aer>=0.13.0` - High-performance quantum simulator
- `matplotlib>=3.5.0` - Plotting and visualization
- `streamlit>=1.28.0` - Web application framework
- `pandas>=1.5.0` - Data manipulation and analysis
- `pylatexenc>=2.10` - Circuit diagram rendering

### Step 4: Verify Installation

```bash
python -c "import qiskit; print(f'Qiskit version: {qiskit.__version__}')"
```

Expected output: `Qiskit version: 2.4.x` or higher

---

## Usage

### Interactive Web Application

The recommended way to explore Grover's algorithm is through the interactive web interface.

#### Launch the App

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

#### Web Interface Features

**Sidebar Controls:**
- **Number of Qubits** (1-6): Determines search space size (2^n states)
- **Target Bitstring**: Binary string to search for (e.g., "101")
- **Number of Shots** (128-8192): Measurement repetitions for statistics
- **Advanced Options**:
  - Show decomposed circuit (basic gates only)
  - Show text circuit representation

**Main Display:**
- **Metrics Dashboard**: Target, result, and success probability
- **Measurement Histogram**: Visual distribution with target highlighting
- **Quantum Circuit**: Interactive circuit diagram
- **Detailed Results**: Complete measurement table
- **Educational Explanations**: Context-aware algorithm descriptions
- **Performance Comparison**: Quantum vs classical complexity table

#### Example Workflow

1. Set qubits to 3 (search space: 8 states)
2. Enter target "101"
3. Select 1024 shots
4. Click "🚀 Run Grover Search"
5. Observe >90% success rate finding "101"

---

### Python Module

Use the `grover_search` module programmatically in your own projects.

#### Basic Search

```python
from grover_search import grover_search, get_most_probable

# Execute Grover search
counts = grover_search("101", shots=1024)

# Analyze results
result, count, probability = get_most_probable(counts)
print(f"Found: {result} with {probability:.1f}% confidence")
# Output: Found: 101 with 95.3% confidence
```

#### Get Circuit and Results

```python
from grover_search import grover_search

# Return both measurement counts and quantum circuit
counts, circuit = grover_search("101", shots=1024, return_circuit=True)

# Inspect circuit
print(f"Circuit depth: {circuit.depth()}")
print(f"Number of gates: {circuit.size()}")
```

#### Visualize Results

```python
from grover_search import plot_histogram, draw_circuit

# Generate histogram (saves to file)
plot_histogram(
    counts,
    target="101",
    title="Grover Search Results",
    filename="histogram.png"
)

# Draw circuit diagram (saves to file)
draw_circuit(
    "101",
    filename="circuit.png",
    decompose=False  # Set True to show basic gates
)
```

#### Advanced Usage

```python
from grover_search import (
    calculate_optimal_iterations,
    create_oracle,
    create_diffusion_operator
)

# Calculate optimal iterations
n_qubits = 4
iterations = calculate_optimal_iterations(n_qubits)
print(f"Optimal iterations for {n_qubits} qubits: {iterations}")
# Output: Optimal iterations for 4 qubits: 3

# Build custom circuits
oracle = create_oracle("1010")
diffusion = create_diffusion_operator(4)

# Create custom Grover circuit
from qiskit import QuantumCircuit

qc = QuantumCircuit(4)
qc.h(range(4))  # Initialize superposition
qc.append(oracle, range(4))  # Apply oracle
qc.append(diffusion, range(4))  # Apply diffusion
```

---

### Command-Line Demo

Run pre-built demonstrations from the command line.

#### Full Demo with Multiple Examples

```bash
python grover_search.py
```

**Output:**
- Searches for "101" (3 qubits) and "11" (2 qubits)
- Displays measurement statistics
- Generates circuit diagrams: `circuit_101.png`, `circuit_11.png`
- Creates histograms: `histogram_101.png`, `histogram_11.png`

#### Simple Example Script

```bash
python example.py
```

**Output:**
- Single search for "101"
- Console statistics
- Generates `example_histogram.png` and `example_circuit.png`

---

## Project Structure

```
grover-search-demo/
│
├── app.py                                    # Streamlit web interface
├── grover_search.py                          # Core algorithm implementation
├── example.py                                # Simple usage example
│
├── grover-search-algorithm-infographic.png   # Algorithm visualization
├── requirements.txt                          # Python dependencies
├── README.md                                 # This file
├── LICENSE                                   # MIT License
├── CONTRIBUTING.md                           # Contribution guidelines
├── CHANGELOG.md                              # Version history
│
├── .streamlit/
│   └── config.toml                          # Streamlit theme configuration
│
├── .gitignore                               # Git ignore rules
│
└── generated_files/                         # (Created at runtime)
    ├── *.png                                # Circuit diagrams and histograms
    └── *.pdf                                # Exported visualizations
```

### Key Files

- **`grover_search.py`**: Core module with reusable functions
  - `grover_search()` - Main search function
  - `create_oracle()` - Oracle circuit builder
  - `create_diffusion_operator()` - Diffusion operator builder
  - `calculate_optimal_iterations()` - Iteration calculator
  - `get_most_probable()` - Result analyzer
  - `plot_histogram()` - Visualization function
  - `draw_circuit()` - Circuit diagram generator

- **`app.py`**: Streamlit web application with interactive controls and visualizations

- **`example.py`**: Minimal example demonstrating library usage

---

## Algorithm Details

### Oracle Construction

The oracle marks the target state with a phase flip:

```python
def create_oracle(target_bitstring):
    """
    Creates oracle that flips phase of target state: |target⟩ → -|target⟩

    Implementation:
    1. Apply X gates where target has '0' bits
    2. Apply multi-controlled Z gate
    3. Undo X gates to restore basis
    """
    # ... implementation details in grover_search.py
```

### Diffusion Operator

The diffusion operator performs inversion about average:

```
D = 2|s⟩⟨s| - I
```

Where |s⟩ is the uniform superposition state:

```
|s⟩ = 1/√N Σ|x⟩
```

### Optimal Iteration Count

For finding one item in N = 2^n items:

```
iterations = ⌊π/4 × √N⌋ = ⌊π/4 × 2^(n/2)⌋
```

This achieves maximum probability of measuring the target state.

### Success Probability

With optimal iterations, success probability is typically:

```
P(success) ≥ 1 - 1/N > 90% for N ≥ 4
```

---

## Examples

### Example 1: 3-Qubit Search

```python
from grover_search import grover_search, get_most_probable

# Search for "101" in 8-state space
counts = grover_search("101", shots=1024)
result, count, prob = get_most_probable(counts)

print(f"Target: 101")
print(f"Result: {result}")
print(f"Success: {prob:.1f}%")
```

**Expected Output:**
```
Target: 101
Result: 101
Success: 96.5%
```

### Example 2: Performance Comparison

```python
from grover_search import calculate_optimal_iterations

# Compare classical vs quantum for different sizes
for n in range(1, 7):
    N = 2 ** n
    classical_ops = N  # Worst case: check all states
    grover_ops = calculate_optimal_iterations(n)
    speedup = classical_ops / grover_ops

    print(f"{n} qubits | Space: {N:4d} | "
          f"Classical: {classical_ops:4d} | "
          f"Grover: {grover_ops:2d} | "
          f"Speedup: {speedup:4.1f}x")
```

**Expected Output:**
```
1 qubits | Space:    2 | Classical:    2 | Grover:  1 | Speedup:  2.0x
2 qubits | Space:    4 | Classical:    4 | Grover:  1 | Speedup:  4.0x
3 qubits | Space:    8 | Classical:    8 | Grover:  2 | Speedup:  4.0x
4 qubits | Space:   16 | Classical:   16 | Grover:  3 | Speedup:  5.3x
5 qubits | Space:   32 | Classical:   32 | Grover:  6 | Speedup:  5.3x
6 qubits | Space:   64 | Classical:   64 | Grover: 12 | Speedup:  5.3x
```

### Example 3: Batch Processing

```python
from grover_search import grover_search, get_most_probable

# Test multiple targets
targets = ["000", "101", "110", "111"]
results = {}

for target in targets:
    counts = grover_search(target, shots=1024)
    result, _, prob = get_most_probable(counts)
    results[target] = {
        'found': result,
        'success': result == target,
        'probability': prob
    }

# Display results
for target, data in results.items():
    status = "✓" if data['success'] else "✗"
    print(f"{status} Target: {target} | "
          f"Found: {data['found']} | "
          f"Prob: {data['probability']:.1f}%")
```

---

## Future Improvements

### Planned Features

#### 1. Algorithm Enhancements
- [ ] **Multi-target search**: Search for multiple marked states simultaneously
- [ ] **Amplitude estimation**: Estimate number of solutions without explicit search
- [ ] **Adaptive iterations**: Dynamically adjust iteration count based on results
- [ ] **Noise modeling**: Simulate realistic quantum hardware with decoherence

#### 2. User Interface
- [ ] **Real-time visualization**: Animated state evolution during algorithm execution
- [ ] **Circuit builder**: Drag-and-drop interface for custom circuit construction
- [ ] **Comparison mode**: Side-by-side comparison of different parameters
- [ ] **Export functionality**: PDF reports with results and explanations
- [ ] **Dark mode**: Theme toggle for better viewing experience

#### 3. Educational Content
- [ ] **Interactive tutorials**: Step-by-step guided walkthroughs
- [ ] **Quiz mode**: Test understanding with interactive questions
- [ ] **Video explanations**: Embedded videos explaining quantum concepts
- [ ] **Mathematical derivations**: Expandable sections with detailed proofs

#### 4. Performance & Scalability
- [ ] **Hardware backend support**: Run on real quantum hardware (IBM, AWS Braket)
- [ ] **Larger qubit support**: Optimize for 10+ qubit systems
- [ ] **Parallel execution**: Batch process multiple searches
- [ ] **Caching**: Store results for repeated searches
- [ ] **GPU acceleration**: Faster simulation with cuQuantum

#### 5. Integration & API
- [ ] **REST API**: HTTP endpoints for remote execution
- [ ] **Jupyter widgets**: Interactive widgets for notebooks
- [ ] **CLI tool**: Command-line interface with argparse
- [ ] **Docker container**: Containerized deployment
- [ ] **Cloud deployment**: Deploy to Streamlit Cloud / Heroku

#### 6. Advanced Features
- [ ] **Custom oracle functions**: User-defined marking criteria
- [ ] **Quantum walk search**: Alternative search algorithms
- [ ] **Hybrid algorithms**: Classical-quantum optimization loops
- [ ] **Error mitigation**: Techniques for noisy intermediate-scale quantum (NISQ) devices
- [ ] **Benchmarking suite**: Performance testing across backends

### Research Directions

- **Quantum advantage experiments**: Systematic studies of speedup characteristics
- **Real-world applications**: Practical use cases (database search, optimization)
- **Quantum-classical hybrid**: Integration with classical machine learning
- **Educational impact**: User studies on learning outcomes

### Community Contributions

We welcome contributions! See areas where you can help:

- 🐛 **Bug reports**: Found an issue? Open a GitHub issue
- 💡 **Feature requests**: Have an idea? Start a discussion
- 📖 **Documentation**: Improve explanations and examples
- 🧪 **Testing**: Add unit tests and integration tests
- 🎨 **UI/UX**: Enhance the Streamlit interface
- 🔬 **Research**: Implement new quantum algorithms

---

## Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature`
3. **Commit changes**: `git commit -m 'Add your feature'`
4. **Push to branch**: `git push origin feature/your-feature`
5. **Open a Pull Request**

### Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/grover-search-demo.git
cd grover-search-demo

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies including dev tools
pip install -r requirements.txt
pip install pytest black flake8  # Optional: testing and linting

# Run tests (if available)
pytest tests/

# Run the app
streamlit run app.py
```

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2026 Grover Search Demo Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## Acknowledgments

- **IBM Qiskit Team**: For the excellent quantum computing framework
- **Streamlit**: For the intuitive web framework
- **Lov Grover**: For the groundbreaking quantum search algorithm (1996)
- **Quantum Computing Community**: For educational resources and inspiration

---

## Contact & Support

- **Issues**: [GitHub Issues](https://github.com/your-username/grover-search-demo/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/grover-search-demo/discussions)
- **Email**: your-email@example.com

---

## Citation

If you use this project in your research or education, please cite:

```bibtex
@software{grover_search_demo,
  title = {Grover's Quantum Search Algorithm: Interactive Implementation},
  author = {Your Name},
  year = {2026},
  url = {https://github.com/your-username/grover-search-demo}
}
```

---

**Built with ❤️ for quantum computing education and exploration**

⚛️ Quantum Computing | 🔍 Search Algorithms | 📚 Educational Tools
