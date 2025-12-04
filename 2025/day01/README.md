# Day 01: [Puzzle Title]

[Link to puzzle](https://adventofcode.com/2025/day/01)

## Part 1

Based on a set of instructions on how to move a wheel in a lock, find out the number of times you end up pointing to 0.

The wheel goes from 0 to 99.

Input comes in lines of Ln or Rn where L and R tell you to turn left or right and n is the number of moves you should do.

### Approach

For each line, add or subtract the number of moves and take the modulo 100. If the result is 0, add to a count.

## Part 2

Instead of the wheel ending up in 0, count all the times it passes through 0.

### Approach

In this case I did a bruteforce approach of just moving the counter up and down simulating the wheel and counting.

## Learnings

Simple brute force works and is fast.

## Alternative Approaches

Would like to review later for a better solution.
