# Complexity Analysis

In this lab, you will implement several algorithms with different time complexities and measure how their runtime changes as input size grows. You will visualize the change by graphing the results in [Desmos Graphing Calculator](https://www.desmos.com/calculator) to see the underlying growth patterns visually. 

## Instructions

The lab repository comes with a template file `complexity.py` which contains 
a `Timer` class and set of functions. The `Timer` is already implemented for you. You only need to implement the algorithms themselves and adjust input sizes for each algorithm.

## Part 1: Implement the algorithms

Implement each of the following functions in the template:

- **`random_access(array, index)`**: given an array and an index, return the element at `array[index]`.
- **`binary_search(array, target)`**: search a sorted array for `target` using binary search. Return the index if found, or `-1` if not. 
- **`linear_search(array, target)`**: search an array for `target` by checking each element in order. Return the index if found, or `-1` if not.
- **`builtin_sort(array)`**: sort an array in-place using Python's built-in `array.sort()` method.
- **`quadratic_sort(array)`**: sort an array in-place by implementing bubble sort, insertion sort, or selection sort (your choice).
- **`fibonacci(n)`**: compute the nth Fibonacci number recursively (no memoization).


## Part 2: Run the timing infrastructure

- The provided timing code calls each function repeatedly across a range of input sizes and records the actual time each call takes to run.
- You need to generate 5-10 data points for each algorithm, enough to see a consistent growth rate when you graph the results.
- You need to choose appropriate input sizes for your algorithms to see the growth rate. Input size is the N in O(N).
- Choose an initial input size to see a noticeable runtime, but not too slow that you get bored waiting for your algorithm to complete.
- Each subsequent input size should be large enough to show a statistically significant increase in runtime. There's no single correct answer here, since the right range depends on both the algorithm's complexity and how fast your computer is. 
  - `random_access` should show no or very little growth regardless of input size.
  - Faster algorithms like `binary_search` and `linear_search` may show no measurable difference in runtime until N reaches the hundreds of thousands or millions. 
  - Slower algorithms (like `quadratic_sort`) may become noticeably slow at just a few thousand.
  - The slowest algorithm is `fibonacci`. Keep N under 50 or so.
- If your results show almost no variation in runtime across your range, then your input sizes are either too small or your increments are too close together. Increase them, potentially by an order of magnitude, and try again. If a run takes too long to finish, your input sizes are too large. **Note:** you can kill a running Python program with `Ctrl+C`.
- Your goal is to find a range for each algorithm where the runtime differences are large enough to produce a meaningful curve when graphed, without any single run taking so long that it slows down your progress through the lab.
- The timing infrastructure outputs each result in CSV format which you can copy-and-paste directly into Desmos.

## Part 3: Plot and fit the results

- Paste each algorithm's CSV output into [Desmos](https://www.desmos.com/calculator). Desmos will plot the algorithm's runtime as a function of input size.

![Desmos Graphing Calculator](desmos.png)

- You should see a line of results that follow a pretty obvious trend.
- In a new expression line, try to fit a regression against your points. Some examples:
  - Linear: `y_1 ~ mx_1 + b`
  - Log: `y_1 ~ a log x_1`
  - Log-Linear: `y_1 ~ x_1 * a log x_1`  - Quadratic:  `y_1 ~ a x_1^2`
  - Exponential: `y_1 ~ ab^x_1`


## Reflection
- Look at the shape of each curve. Does it match the growth rate you'd expect from its Big-O complexity? You can refer to the [Big-O cheatsheet](https://www.bigocheatsheet.com) for reference. If you got different results, what do you think happened?
- Which growth rate surprised you the most, and why?
- Compare graphs for the following algorithms. At what input size does the difference become visually obvious between:
  - `binary_search` and `linear_search`
  - `linear_search` and `builtin_sort`
  - `builtin_sort` and `quadratic_sort`
- Let's assume you are working on a program that has to process millions of data points and return a result in less than 1 second. What is the slowest time complexity your algorithm can reasonably be (constant, linear, quadratic, etc.) and why?


## Acknowledgements

The Desmos Graphing Calculator is provided by Desmos Studio, a Public Benefit Corporation.
