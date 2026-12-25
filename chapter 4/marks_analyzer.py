"""
Chapter 4: Message Passing with MPI
Problem: find the average, highest mark and number of passes for a class.
Topics : Scatter and Reduce
"""
from mpi4py import MPI

PASS_MARK = 50

comm = MPI.COMM_WORLD
rank = comm.Get_rank()  # ID of this process
size = comm.Get_size()  # total number of processes

if rank == 0:
    # Only the root process has the full list of marks
    marks = [78, 45, 92, 66, 38, 81, 55, 49, 73, 88, 60, 95]
    # Make one group of marks for each process
    chunks = [marks[i::size] for i in range(size)]

    print("=== Class Marks Analyzer ===")
    print(f"Marks: {marks}")
    print(f"Processes used: {size}")
    for number, chunk in enumerate(chunks):
        print(f"Process {number} gets {chunk}")
else:
    chunks = None

# SCATTER: each process receives its own group
my_marks = comm.scatter(chunks, root=0)

# Each process works only on its own group
my_total = sum(my_marks)
my_highest = max(my_marks, default=0)
my_passed = sum(1 for mark in my_marks if mark >= PASS_MARK)
my_count = len(my_marks)

# REDUCE: combine the partial answers on the root process
total = comm.reduce(my_total, op=MPI.SUM, root=0)
highest = comm.reduce(my_highest, op=MPI.MAX, root=0)
passed = comm.reduce(my_passed, op=MPI.SUM, root=0)
count = comm.reduce(my_count, op=MPI.SUM, root=0)

if rank == 0:
    print("\n=== Result ===")
    print(f"Students     : {count}")
    print(f"Average mark : {total / count:.2f}")
    print(f"Highest mark : {highest}")
    print(f"Passed       : {passed}")
    print(f"Failed       : {count - passed}")
