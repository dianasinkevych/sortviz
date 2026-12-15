# SortViz Specification
## 1. Project Overview

SortViz is a Python package for studying, benchmarking, and visualizing sorting algorithms. The project allows users to compare algorithm behavior, collect performance statistics, and analyze complexity on different types of datasets.

## 2. Objectives

The main objectives of the project are:

implement several sorting algorithms;
visualize algorithm execution step by step;
collect execution statistics;
compare algorithm performance;
benchmark algorithms on datasets of various sizes;
analyze empirical time complexity.

## 3. Implemented Algorithms

The system provides the following sorting algorithms:

Bubble Sort
Selection Sort
Insertion Sort
Merge Sort
Quick Sort
Heap Sort
Shell Sort
Counting Sort

## 4. Dataset Types

The system supports multiple dataset generators:

Random data
Sorted data
Reverse-sorted data
Nearly sorted data
Few unique values data

## 5. Functional Requirements

The system shall:

Generate datasets of specified size.

Execute any supported sorting algorithm.

Record sorting events:
comparisons;
swaps;
writes.

Store array snapshots for visualization.

Measure execution time.

Calculate performance metrics:
comparisons;
swaps;
writes;
array writes;
execution time.

Run benchmarks for multiple algorithms.

Export benchmark results to CSV files.

Analyze benchmark results.

Estimate empirical algorithm complexity.

Provide a command-line interface for running experiments.

## 6. Non-Functional Requirements
### 1 Performance

The system should support datasets containing at least several thousand elements.

### 2 Modularity

The code should be organized into independent modules.

### 3 Maintainability

Each public function and class should have documentation.

### 4 Reproducibility

Experiments should support fixed random seeds.

## 7. Project Structure
sortviz/
├── algorithms/
├── analysis/
├── core/
├── visualization
├── datasets.py
├── cli.py
├── main.py
├── __init__.py
 
tests/
 
examples/
 
README.md
SPEC.md
LICENSE
pyproject.toml

## 8. Technologies

The project is implemented using:

Python 3.10+
NumPy
Pandas
Matplotlib
PyTest

## 9. Expected Results

The system should allow users to:

visualize sorting processes;
compare algorithm behavior;
collect statistical metrics;
evaluate empirical complexity;
generate benchmark reports.


## 10. Quality Requirements

- All public functions and methods validate their input and raise
  `TypeError` / `ValueError` with clear messages.
- Public classes, methods and functions have full docstrings with examples.
- Code follows PEP 8; the package combines OOP (`Tracer`, `Step`) and
  functional style (generators, `yield from`).
- README content (except the title block) is written in English.
- `examples/demo.ipynb` demonstrates the package on a real dataset.