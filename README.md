# Python Utility: AT Content & Complement Calculator

This repository contains a simple Python utility for basic DNA sequence analysis.
The script calculates AT content percentage and generates the complementary DNA sequence.

## Features
- Calculates length of a DNA sequence
- Computes AT content percentage
- Generates complementary DNA sequence
- Input validation for sequence correctness

## Requirements
- Python 3.x
- No external libraries required

## Usage

```python
from at_comple import at_comple

sequence = "ATGCGTAA"
result = at_comple(sequence)

print(result)
