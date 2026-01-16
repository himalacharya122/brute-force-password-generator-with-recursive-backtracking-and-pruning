# Brute Force Password Generator

Welcome to the documentation for the **Brute Force Password Generator using Recursive Backtracking and Pruning**.

This project generates all valid passwords of a given length while respecting predefined constraints and efficiently pruning invalid branches to reduce unnecessary computation.

---

## Key Features

- Recursive backtracking algorithm  
- Constraint-based password generation  
- Pruning optimization for performance  
- Category rules (capital, lowercase, digit, symbol)  
- Statistics tracking for efficiency analysis  

---

## Algorithm Strategy

The generator explores all combinations recursively.  
Before continuing deeper, it checks whether the remaining positions can still satisfy missing constraints. If not, the branch is **pruned early**, improving performance.

---

## Modules

Use the navigation sidebar to explore:

- `main` — Application entry point  
- `password_generator` — Backtracking algorithm  
- `utils` — Password validation logic  

---

## Purpose

This project demonstrates how **brute force search becomes practical when combined with pruning**, making exponential problems manageable for learning and experimentation.
