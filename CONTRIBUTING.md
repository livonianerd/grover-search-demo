# Contributing to Grover Search Demo

Thank you for your interest in contributing to the Grover Search Demo project! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Process](#development-process)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Documentation](#documentation)
- [Submitting Changes](#submitting-changes)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors, regardless of background or experience level.

### Expected Behavior

- Be respectful and constructive in communication
- Welcome newcomers and help them get started
- Accept constructive criticism gracefully
- Focus on what is best for the project and community

## Getting Started

### Prerequisites

- Python 3.12 or higher
- Git
- Basic understanding of quantum computing (helpful but not required)
- Familiarity with Qiskit (helpful but not required)

### Setting Up Development Environment

1. **Fork the repository** on GitHub

2. **Clone your fork**:
   ```bash
   git clone https://github.com/your-username/grover-search-demo.git
   cd grover-search-demo
   ```

3. **Add upstream remote**:
   ```bash
   git remote add upstream https://github.com/original-owner/grover-search-demo.git
   ```

4. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

5. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install pytest black flake8 mypy  # Development tools
   ```

6. **Verify installation**:
   ```bash
   python grover_search.py
   streamlit run app.py
   ```

## Development Process

### Branching Strategy

- `main` - Stable, production-ready code
- `develop` - Integration branch for features
- `feature/*` - New features or enhancements
- `bugfix/*` - Bug fixes
- `docs/*` - Documentation improvements

### Creating a Feature Branch

```bash
# Update your fork
git checkout main
git fetch upstream
git merge upstream/main

# Create feature branch
git checkout -b feature/your-feature-name
```

### Making Changes

1. **Write code** following our [coding standards](#coding-standards)
2. **Test your changes** thoroughly
3. **Update documentation** if needed
4. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: brief description

   - Detailed point 1
   - Detailed point 2
   - Closes #123"
   ```

## Coding Standards

### Python Style Guide

We follow [PEP 8](https://pep8.org/) with some modifications:

- **Line length**: 100 characters (not 79)
- **Indentation**: 4 spaces
- **Quotes**: Double quotes for strings
- **Imports**: Grouped (stdlib, third-party, local) and sorted

### Code Formatting

Use `black` for automatic formatting:

```bash
black grover_search.py app.py example.py
```

### Linting

Check code quality with `flake8`:

```bash
flake8 grover_search.py app.py example.py --max-line-length=100
```

### Type Hints

Add type hints to new functions:

```python
def grover_search(
    target_bitstring: str,
    shots: int = 1024,
    return_circuit: bool = False
) -> Union[dict, tuple[dict, QuantumCircuit]]:
    """Execute Grover's search algorithm."""
    ...
```

### Docstrings

Use Google-style docstrings:

```python
def create_oracle(target_bitstring: str) -> QuantumCircuit:
    """
    Create an oracle that marks the target bitstring.

    Args:
        target_bitstring: The target bitstring to search for (e.g., "101")

    Returns:
        Oracle circuit that marks the target state

    Example:
        >>> oracle = create_oracle("101")
        >>> print(oracle)
    """
    ...
```

## Testing Guidelines

### Writing Tests

Create tests in the `tests/` directory:

```python
# tests/test_grover_search.py
import pytest
from grover_search import grover_search, calculate_optimal_iterations

def test_optimal_iterations():
    """Test optimal iteration calculation."""
    assert calculate_optimal_iterations(1) == 1
    assert calculate_optimal_iterations(2) == 1
    assert calculate_optimal_iterations(3) == 2
    assert calculate_optimal_iterations(4) == 3

def test_grover_search_basic():
    """Test basic Grover search."""
    counts = grover_search("101", shots=1024)
    assert "101" in counts
    assert counts["101"] > 900  # Should have >90% success rate
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=grover_search tests/

# Run specific test
pytest tests/test_grover_search.py::test_optimal_iterations
```

## Documentation

### Code Comments

- **Why, not what**: Explain reasoning, not obvious operations
- **Complex logic**: Add comments for non-trivial algorithms
- **TODOs**: Mark future improvements with `# TODO: description`

Good:
```python
# Apply X gates where target has '0' to convert search into finding |111...1⟩
for i, bit in enumerate(target_bitstring):
    if bit == '0':
        oracle.x(i)
```

Bad:
```python
# Loop through bits
for i, bit in enumerate(target_bitstring):
    if bit == '0':
        oracle.x(i)  # Apply X gate
```

### README Updates

Update README.md when adding:
- New features
- New dependencies
- API changes
- Usage examples

### Docstring Coverage

Ensure all public functions have docstrings:

```bash
# Check coverage
pydocstyle grover_search.py
```

## Submitting Changes

### Before Submitting

1. **Test thoroughly**:
   ```bash
   pytest
   python grover_search.py
   streamlit run app.py
   ```

2. **Format code**:
   ```bash
   black .
   ```

3. **Check linting**:
   ```bash
   flake8 . --max-line-length=100
   ```

4. **Update documentation**:
   - README.md (if applicable)
   - Docstrings
   - Comments

### Pull Request Process

1. **Push your branch**:
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request** on GitHub with:
   - Clear title describing the change
   - Detailed description of what and why
   - Reference related issues (e.g., "Closes #123")
   - Screenshots for UI changes

3. **PR Template**:
   ```markdown
   ## Description
   Brief description of changes

   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Performance improvement

   ## Testing
   - [ ] Added/updated tests
   - [ ] All tests pass
   - [ ] Tested locally

   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Documentation updated
   - [ ] No breaking changes
   - [ ] Commits are clear and descriptive
   ```

4. **Review Process**:
   - Address reviewer feedback
   - Make requested changes
   - Keep PR focused and concise

### After Merging

1. **Delete feature branch**:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. **Update local main**:
   ```bash
   git checkout main
   git pull upstream main
   ```

## Areas for Contribution

### High Priority

- 🐛 **Bug fixes**: Check open issues labeled "bug"
- 📖 **Documentation**: Improve examples and explanations
- 🧪 **Testing**: Add unit tests and integration tests
- ♿ **Accessibility**: Improve UI/UX for all users

### Medium Priority

- ✨ **New features**: Implement items from "Future Improvements"
- 🎨 **UI improvements**: Enhance Streamlit interface
- ⚡ **Performance**: Optimize simulation speed
- 🌐 **Internationalization**: Add multi-language support

### Advanced Contributions

- 🔬 **Algorithm research**: Implement new quantum algorithms
- 🏗️ **Architecture**: Refactor for better modularity
- 🚀 **Deployment**: CI/CD, Docker, cloud deployment
- 🔌 **Hardware integration**: Support for real quantum devices

## Questions or Need Help?

- 💬 **GitHub Discussions**: Ask questions and share ideas
- 🐛 **GitHub Issues**: Report bugs or request features
- 📧 **Email**: Contact maintainers directly

## Recognition

Contributors will be acknowledged in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to quantum computing education! 🎉⚛️
