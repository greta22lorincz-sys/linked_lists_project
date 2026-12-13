# Persistent Immutable Linked List

## Description

This project implements a persistent and immutable
singly linked list in Python.

Each operation creates a new version instead of
modifying the original list.

## Main features

- Adding elements
- Removing elements
- Searching for elements
- Lazy traversal
- Structural sharing
- Immutable nodes
- Property-based testing

## Architecture

domain.py:
Defines the data structures.

core.py:
Contains the main functions and operations.

app.py:
Runs the application and displays results.

benchmark.py:
Compares insertion performance.

tests:
Contains example-based and property-based tests.

## Complexity

Prepend: O(1)
First: O(1)
Tail: O(1)
Search: O(n)
Removal: O(n)
Traversal: O(n)

## Technologies

Python
Dataclasses
Generators
Hypothesis
Pytest