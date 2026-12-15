# SortViz

SortViz is a tool for visualizing sorting algorithms in GIF format. The project helps you explore the process of sorting an array and observe how its elements change at each step.

## Features

- Visualization of eight sorting algorithms:
  - Bubble Sort
  - Insertion Sort
  - Selection Sort
  - Merge Sort
  - Quick Sort
  - Heap Sort
  - Shell Sort
  - Counting Sort
- Display of sorting steps.
- Visual representation of array values.
- Saving animations in GIF format.
- Selecting the algorithm, input array, and output file name via the command line.

## Requirements

- Python 3.10 or newer.
- pip for installing dependencies.

## Installing from Source Code

Navigate to the project’s root folder and run:

```bash
python3 -m pip install -e .
```

This command will install SortViz in development mode along with the necessary dependencies.

## Usage

### Viewing Available Options

```bash
sortviz --help
```

### Running Bubble Sort

```bash
sortviz --algorithm bubble --array 5 3 1 4 2 --output bubble.gif
```

### Running Insertion Sort

```bash
sortviz --algorithm insertion --array 5 2 4 1 3 --output insertion.gif
```

### Running Quick Sort

```bash
sortviz --algorithm quick --array 8 3 6 1 5 --output quick.gif
```

### Running Another Algorithm

Instead of `bubble`, you can specify one of the available algorithms:

`insertion`, `selection`, `merge`, `quick`, `heap`, `shell`, `counting`.

For example:

```bash
sortviz --algorithm heap --array 9 4 7 1 3 --output heap.gif
```

The GIF file is saved to the path specified by the `--output` option. If only the filename is specified, it is saved to the current working directory.

## Installing the Pre-built Package

If there is a pre-built `.whl` file in the `dist` folder, you can install the package using the following command:

```bash
python3 -m pip install dist/sortviz-0.1.0-py3-none-any.whl
```

After installation, run:

```bash
sortviz --help
```

## Dependencies

- matplotlib — for creating visualizations and animations.
- pillow — for working with images and saving GIFs.

## Purpose

The project is designed for educational research into sorting algorithms and for visually demonstrating how they work.