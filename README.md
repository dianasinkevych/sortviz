
    Спеціальні мови програмування
    Тема: побудова аналітичного Python пакету візуалізації алгоритмів сортування
    Виконали: Сінкевич Діана, Андрусишин Евеліна

# SortViz
## Overview

SortViz is a Python package for studying, visualizing, and benchmarking sorting algorithms. The project allows users to observe sorting step by step, generate animated GIF visualizations, collect execution statistics, compare algorithm performance, and analyze empirical complexity.

The package is intended for educational purposes and helps demonstrate how different sorting algorithms behave on various types of datasets.

## Features
### Sorting Algorithms

The following algorithms are implemented:

<ul>
<li>Bubble Sort</li>
<li>Insertion Sort</li>
<li>Selection Sort</li>
<li>Merge Sort</li>
<li>Quick Sort</li>
<li>Heap Sort</li>
<li>Shell Sort</li>
<li>Counting Sort</li>
</ul>

### Visualization

<ul>
<li>Step-by-step algorithm visualization</li>
<li>Array state tracking during execution</li>
<li>GIF animation generation</li>
<li>Custom input arrays</li>
</ul>

### Benchmarking

<ul>
<li>Execution time measurement</li>
<li>Comparison counting</li>
<li>Swap counting</li>
<li>Write counting</li>
<li>Total array write statistics</li>
<li>Benchmarking multiple algorithms</li>
</ul>

### Dataset Generation

Supported dataset types:
<ul>
<li>Random</li>
<li>Sorted</li>
<li>Reverse-sorted</li>
<li>Nearly sorted</li>
<li>Few unique values</li>
</ul> 

### Analysis

<ul>
<li>CSV export of benchmark results</li>
<li>Complexity estimation</li>
<li>Performance comparison across algorithms</li>
<li>Aggregation of experimental results</li>
</ul>

## Project Structure

sortviz/

├── algorithms/

├── analysis/

├── core/

├── cli.py

├── __init__.py
 
tests/

examples/
 
README.md


SPEC.md

LICENSE

pyproject.toml

## Requirements

Python 3.10 or newer

pip

## Installation

Install from Source

    python -m pip install -e .

For development:

    python -m pip install -e ".[dev]"
## Usage
Show Available Options

    sortviz --help
Generate a Visualization

    sortviz --algorithm bubble --array 5 3 1 4 2 --output bubble.gif

Available algorithms:

*    bubble
*    insertion
*    selection
*    merge
*    quick
*    heap
*    shell
*    counting

Example:

    sortviz --algorithm quick --array 8 3 6 1 5 --output quick.gif

Generated GIF files are saved to the location specified by the `--output` parameter.

## Benchmark Example

The package can also be used programmatically.

    from sortviz.benchmark import run_experiment
Experiments can be executed on multiple algorithms and datasets while collecting performance metrics.

## Python API

    from sortviz import ALGORITHMS, run_experiment, sort
    from sortviz.visualization import plot_metric

    print(sort([5, 2, 9, 1], "merge"))

    rows = run_experiment(ALGORITHMS, sizes=(100, 200, 400), datasets=["random"])
    plot_metric(rows, "comparisons", dataset="random",
                save_path="comparisons.png", log=True, exclude=["Counting"])

## Animations

| Bubble Sort | Quick Sort |
|---|---|
| ![bubble](docs/gifs/bubble_sort.gif) | ![quick](docs/gifs/quick_sort.gif) |

## Collected Metrics

The following metrics are supported:

* Comparisons
* Swaps
* Writes
* Array Writes
* Execution Time

## Testing

Run unit tests using:

* pytest
* Dependencies
* NumPy
* Pandas
* Matplotlib
* Pillow
* PyTest (development)
* 
## Documentation

Additional information can be found in:

    README.md
    SPEC.md
    examples/demo.ipynb
    License

This project is distributed under the MIT License.

## Purpose

The purpose of this project is to provide an educational environment for exploring sorting algorithms, evaluating their performance, and studying their empirical computational complexity through visualization and experimentation.