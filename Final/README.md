# METCS 526 Fall 2026 - Final

### Author: Tyler Hunt; Professor: Dr. David Mellor

## Introduction
<p>For this Final Exam, I wrote algorithms to solve problems related to a longest downhill ski run, a flooding village
simulation, and paving trails between park locations via Kruskal's Algorithm.</p>

<p>In ski.py (Problem 1), I used a dynamic programming approach that solves subproblems for the longest ski run starting
at local minima, then working up through cells with increasing elevation values using the DP values of lower-value neighboring
cells.</p>

<p>In flood.py (Problem 2), I used a binary max heap and running math calculations to optimize the flood simulation enough
to run quickly on very large input sizes.</p>

<p>In kruskal.py (Problem 3), I solved the park trails problem by implementing Kruskal's Algorithm for Minimum Spanning Trees 
with my own Union/Find logic that uses a dictionary to represent group leader hierarchies.</p>

## Algorithm

### Problem 1
<p>My algorithm for the longest downhill ski run problem uses a few matrices and a queue to put together an O(n) dynamic 
programming solution. The mountain is represented by a 2-D matrix along with matrices to store DP values (the longest
downhill ski run that starts at each specific cell) and the amount of lower-value neighbors that need to be processed before
that given cell can then be processed. In this context, "processing" means using the cell's highest possible DP value
to update the DP values of all its greater-value neighbors. A cell is only processed once all of its lower-value neighbors
have been processed, thus guaranteeing that the cell's maximum DP value is used to expand out to its neighbors. For the queue, I just
made a quick and simple linked-list structure with head and tail pointers for O(1) enqueuing and O(1) dequeuing.</p>

<p>The mountain isn't explicitly turned into a graph in the code, but it effectively becomes a DAG with the way in which I process
its cells. With vertices as cells in the mountain matrix, edges can represent valid paths between cells. Paths are only valid if they 
move to a cell with a strictly smaller elevation, so the edge has to be directed from the larger cell to the smaller cell. Cycles can't
exist in this graph, since edges can never point back toward a cell that was previously visited due to the directed edges that only
move to smaller value vertices. Using this graph representation to inform my approach, I decided to work from the bottom of the DAG 
upwards, solving the smaller DP subproblems from the endpoints of the DAG and progressing up to its roots.</p>

<p>The algorithm's sequence starts with initializing each matrix and a queue to store cells that need to be processed next.
Local minima are identified as cells that have zero neighboring cells with lower elevation values, and non-minima are assigned
a positive count of the remaining neighboring cells that must be processed before that cell can be enqueued and eventually
assigned its final DP value. Each local minimum is enqueued for processing during this phase.</p>

<p>Then, the cell processing begins. Each cell is dequeued, and since it now has its highest DP value (due to all of its lower-value
neighbors having been processed already), the cell looks to each of its greater-value neighbors and updates their DP values if necessary.
Extending to another cell simply means adding 1 to the initial cell's DP value and replacing the neighbor's DP value if it ends up being
greater than the neighbor's previous DP value. After processing, each of the greater-value neighbors have their remaining neighbor counts
decremented, and once that count reaches zero, the cell is enqueued for processing. This continues until all cells have been enqueued,
dequeued, and processed, eventually resulting in one cell holding the largest DP value which represents the longest downhill ski path
that we're looking for.</p>

<p>Since each cell is only enqueued and processed once, the time complexity of this algorithm is effectively O(n). While I do loop through
neighboring cells, the maximum number of neighboring cells for any given cell is a constant value (8), so the time complexity factor isn't increased.
The queue doesn't contribute to the time complexity either, since enqueuing and dequeuing are both O(1) operations via my head and tail pointers.
The space complexity is close to O(3n), since I need two m x n matrices for DP values and remaining neighbor counts, plus the queue which
technically never fills to m x n, but approximates to O(n) space since it stores a subset of the mountain matrix at any given time.</p>

### Problem 2

<p>For this flood simulation, I took a greedy approach to fixing the cracks at each time unit. Since the floodwaters are calculated right after
I fix the crack, and since every crack grows the same amount over time, it logically follows that fixing the biggest crack would reduce the 
resultant water level increase the most. Doing any smaller cracks would let the biggest crack contribute a more substantial amount of water
and make it so that the fixing action wasn't as efficient as it could have been.</p>

<p>In the algorithm itself, I worked based on the remaining cracks instead of just looping from 0 to the final 't' value, which can
reduce the amount of loops that need to be performed in some cases depending on the ratio of cracks to the total simulation time. At each
iteration, I followed the steps of adding all new cracks that appear at time 't', fixing the biggest crack, calculating how much the floodwater
level changes based on the remaining active cracks and the ground drain rate, and incrementing the size of every crack. This repeats until either
all cracks have been fixed, or the village's floodwater tolerance threshold has been exceeded.</p>

<p>To optimize this program for exceedingly large input sizes, I first had to decide how to store the active cracks. Since I only need to fix the
biggest crack at any given moment, I realized that I could use a Max Heap to get quick access to that largest crack and log(n) operations on the
heap when inserting or extracting crack sizes. Another optimization I made is to use a running total of every active crack's cumulative size. If
I were to go into a list or queue and increment every single crack size, it would become extremely slow as the amount of active cracks grows.
So, I could instead use a total crack size value that changes whenever an active crack appears, whenever I fix a crack, and whenever the crack
sizes need to grow, for which I can simply add the amount of active cracks to the running total. The only complication with this approach is that
the max heap needs to account for growing cracks even though I can't go in and update the size values. So, I decided to normalize the sizes of every
crack in the heap to be independent of the time it appears at by subtracting the appearance time from its initial size. That way, the
heap can still store the crack that takes the most priority at the current time 't' without having to worry about incrementing, since once the crack
is popped, I can simply add the simulation's current 't' value to obtain the crack's actual size after accounting for growth. The last optimization
I made is the addition of a time skip whenever no active cracks are present. To do this, I just skip to the time that the next crack appears while
doing some math with the ground's drain rate to update the remaining water level properly.</p>

<p>The overall time complexity of this program is O(n log n), since the dominating operations are those of my binary max heap. Insertion and
extraction take O(log n) time on average, and I need to insert and extract each crack once, giving me O(2*nlogn) = O(n log n). My optimizations
for the running total and the time skip made it so that even incrementing active cracks and time segments without active cracks don't expand
the program's time complexity.</p>

### Problem 3

<p>The algorithm for this problem closely follows the process for Kruskal's algorithm as we discussed and went over in class. The most variance
lies in the data structures I decided to use and my Union/Find logic. For the general algorithm process, I begin with each vertex in its own group,
represented by a list of lists that each contain one string (vertex). I also initialize a dictionary that helps my bookkeeping in terms of the leader
vertices for every group. At the beginning, each vertex is the leader of its own group. Then, until I have n - 1 edges, I iterate through the list
of every provided edge and use my Union/Find logic to determine if the edge can be accepted without creating a cycle. Since I sort the edges by
cost and nothing else (using a key function with python's sort() to retain input order), I can iterate sequentially through the edges and end
up with the Minimum Spanning Tree if one exists.</p>

<p>For my Union/Find logic, I use my dictionary of leaders to decide if I can accept the edge or not. The dictionary maps the name of each vertex
to the leader of the group that the vertex resides in, so to start, I "FIND" by traversing up the chain of command for the two vertices that the
current edge connects. If the leaders of each group are different, then I can accept the edge without creating a cycle. If the leaders are the same,
that means the edges are already in the same group and that accepting this edge would create a cycle, so the edge is rejected. Upon finding two
different leaders, the groups are joined by making the leader of the "destination" vertex (the name that appears second for the edge in the input file) 
report to the "source" vertex (the one that appears first) as its new leader. This process repeats until either all of the groups have been joined
(n-1 edges have been accepted) or all edges have been exhausted, the latter meaning that an MST cannot be constructed to connect every vertex.</p>

## Notable Aspects

### Problem 1
<p>The most notable aspect is my choice to use another matrix to represent how many neighbors of each cell still need to be processed. I initially
thought about just checking the DP value and leaving it uninitialized until it's time to process the cell, but doing it with the remaining neighbors
matrix lets me progressively update DP values for cells that haven't been processed yet. I think the other approach could work, but I think it's a
bit easier this way.</p>

### Problem 2
<p>The most notable aspect here is by choice to use my binary max heap that I implemented for Homework 6. It's handy to realize that this heap
structure is efficient and useful when I only care about one item of max/min value at a time and not any of the other present values.</p>


### Problem 3
<p>The most notable thing here is my choice to use a dictionary to keep track of the leaders of each group. I found a dictionary most intuitive, since
it allowed me to retrieve the name of the leader in approximately O(n) time given just the name of the vertex I'm examining.</p>

## How to run

### Problem 1
    python ski.py < (input file)
        To use the text files in the test_files directory, use the following (replacing the file names as needed):
            python ski.py < test_files\ski_input1.txt

### Problem 2
    python flood.py < (input file)
        To use the text files in the test_files directory, use the following (replacing the file name as needed):
            python flood.py < test_files\flood_1.txt

### Problem 3
    python kruskal.py < (input file)
        To use the text files in the test_files directory, use the following (replacing the file name as needed):
            python kruskal.py < test_files\park_input1.txt
