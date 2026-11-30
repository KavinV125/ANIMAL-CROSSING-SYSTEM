# Contributing to ElephantTrack (ARGUS)

Thank you for your interest in contributing to **ElephantTrack / ARGUS**!

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/ANIMAL-CROSSING-SYSTEM.git
   cd ANIMAL-CROSSING-SYSTEM
   ```
3. **Create a feature branch**:
   ```bash
   git checkout -b feat/your-feature-name
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Guidelines

- Keep code modular, readable, and well-documented with docstrings.
- Avoid hardcoding local machine paths; use `pathlib.Path` relative to the repository root.
- Place new image assets under `assets/images/` using `lowercase-kebab-case` filenames.
- Run the test suite before opening a pull request:
  ```bash
  python -m unittest discover -s tests -v
  ```

## Submitting a Pull Request

1. Stage and commit your changes with a clear, descriptive commit message.
2. Push your branch to your fork and open a Pull Request against `main`.
3. Describe what changed, why, and how you tested it.
