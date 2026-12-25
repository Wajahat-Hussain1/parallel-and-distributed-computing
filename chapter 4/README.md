# Chapter 4: Message Passing with MPI

## Overview
This program is a **Class Marks Analyzer**. It finds the average mark, the highest mark and the number of students who passed and failed. The work is split among several processes using **MPI (Message Passing Interface)** through the `mpi4py` library.

It demonstrates two collective operations from Chapter 4: **Scatter** and **Reduce**.

## The Problem
A teacher has a list of student marks and wants a summary. One process could check every mark, but for a very large list the work can be divided, so that each process handles one part and the partial answers are then combined. The list here is small to keep the example easy to follow.

## Key Concepts Demonstrated

- **Rank and Size:**
  Every process runs the same script. `Get_rank()` gives each process its ID, and `Get_size()` gives the number of processes. Process 0 is the root.

- **Scatter (`comm.scatter`):**
  The root splits the marks into one group per process and sends each process its own group.

- **Reduce (`comm.reduce`):**
  Each process sends its partial answer, and MPI combines them on the root. `MPI.SUM` adds totals and counts, and `MPI.MAX` picks the highest mark.

## Execution Output
Running with 4 processes produces:

```text
=== Class Marks Analyzer ===
Marks: [78, 45, 92, 66, 38, 81, 55, 49, 73, 88, 60, 95]
Processes used: 4
Process 0 gets [78, 38, 73]
Process 1 gets [45, 81, 88]
Process 2 gets [92, 55, 60]
Process 3 gets [66, 49, 95]

=== Result ===
Students     : 12
Average mark : 68.33
Highest mark : 95
Passed       : 9
Failed       : 3
```

## Understanding the Execution Flow
1. The root process creates the list of 12 marks and divides it into 4 groups.
2. `scatter` gives one group to each process.
3. Each process calculates the total, highest mark, pass count and number of marks for its group.
4. `reduce` combines these values on the root.
5. The root calculates the average (820 / 12 = 68.33) and prints the result. A mark of 50 or more is a pass.

## How to Run Locally
1. Install [Microsoft MPI](https://www.microsoft.com/download/details.aspx?id=105289) (`msmpisetup.exe`).
2. Install the Python library:

```bash
pip install mpi4py
```

3. Open a new terminal in the repository folder and run:

```bash
cd "chapter 4"
mpiexec -n 4 python marks_analyzer.py
```
