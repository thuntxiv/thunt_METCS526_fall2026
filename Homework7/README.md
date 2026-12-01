# METCS 526 Fall 2026 - HOMEWORK 7

### Author: Tyler Hunt; Professor: Dr. David Mellor

## Introduction
<p>For this homework, I implemented multiple unique sorting algorithms and the Gale-Shapley Algorithm
for Stable Matching. </p>

<p>In problem 1, I implemented insertion sort (insertionSort.py), merge sort (mergeSort.py), and quick sort
(quickSort.py) and tested them on randomly generated sequences of integers of 3 different sizes, plus
one file of repeating integers</p>

<p>In problem 2 (radixSort.py), I implemented LSD (least-significant digit) radix sort and tested it on randomly
generated sequences of positive integers of 3 different sizes, all with varying amounts of digits, plus one file
of repeating integers.</p>

<p>In problem 3 (stableMatching.py), I implemented the Gale-Shapley Algorithm to create a stable matching in the
context of an online dating app with men and women providing ranked lists of all members of the opposite sex.</p>

## Algorithm

### Problem 1

<p>My code implements all the sorting algorithms very closely to their well-known implementations, so I'll
just describe the logic behind each one.</p>

<p>This insertion sort algorithm is based around maintaining sorted and unsorted parts of the list. At the start,
the leftmost element makes up the entirety of the sorted portion, then I iterate to the right. The first element
of the unsorted portion is the new "key" which needs to be inserted into the sorted portion, so I iterate back
to the left and shift over every element greater than the key to the right. Once an element less than or equal to
the key or the beginning of the list is reached, the key's proper place has been found, so the key is inserted and
the sorted portion of the list grows by one element. This repeats until the sorted portion spans the entirety of the
list.</p>

<p>The merge sort algorithm I implemented first splits the array down the middle repeatedly until each element is
in a list by itself. By definition, a list with one or zero elements is sorted, so that's used as the base case for
the main recursive function. Once we have a bunch of single-element or empty lists, we begin merging the smaller lists together
as we fold the recursion back up. When merging, the lists are combined element-by-element based on which of the two
lists' first element is lesser, using the fact that the smaller lists are already sorted. After the merge, a larger sorted
list is produced, which then goes on to be merged with other portions until the list is whole again with its elements
in their proper sorted order.</p>

<p>This quick sort algorithm repeatedly partitions the list into two halves based on a pivot value that's arbitrarily selected
from the list's elements, where after each partition, the elements to the left of the pivot are less than the pivot's value, and
the elements to the right are greater. In my implementation, I went for the simple choice and chose the element at the current
list's highest index as the pivot for each partition. When receiving the initial unsorted list, quick sort begins partitioning
the list and recursively calling itself on the partitioned halves (not always symmetric depending on the pivot's value relative
to the other elements in the list) until the list it's called on is comprised of 0 or 1 elements, which is sorted by definition.
For each partition, I iterate through the list and swap all elements less than the pivot's value with other elements from the left 
side of the current list portion. Since I ignore elements greater than the pivot, those greater elements end up being swapped over to the
right side of the list when the loop finds smaller elements, resulting in two "halves" of elements less than and greater than the pivot, 
respectively, after the partition. No joins need to occur with this implementation, since the array is partitioned in-place and not actually 
split into multiple lists. Once the base case is reached for both sides of the initial partition, the list is already sorted.</p>

<p>To make the input files, I used the python random library to populate three text files with 15, 50, and 500
integer files of varying ranges (-200 to 200 for large so that repeats are guaranteed), and I made an additional
file that repeats 15 integers. These files are named sort_*.txt (small, repeat, medium, large)</p>

### Problem 2

<p>For my radix sort implementation, I chose a radix of 10, since we're only working with positive integers. I also
chose to normalize the number of digits for each integer by using the 10^d method presented to us in class. I add
10 raised to the power of the maximum number of digits of any number in the input, then add that to every number before
doing the radix sort. For the algorithm given in the lecture slides (which I followed), I don't think this is totally
necessary since integer division would make any digits past a number's largest digit equal 0, but I wanted to try my
hand at implementing an idea you showed us. If I decided to turn the numbers into strings and process them that way,
this method would be much more useful.</p>

<p>The way this radix sort algorithm works is by placing every number in the array into buckets based on the value of
its digit in the ones place, then collecting the numbers from each bucket in order before repeating the process for
the tens place, hundreds place, and so on until all digits in the input integers are accounted for. For a radix of
10, numbers are placed into buckets 0-9 depending on the digit value and then collected in the order starting from
bucket 0 and moving up to bucket 9. The placing and collection for each digit iteration is stable, since the order
is entirely based on the original order in the unsorted array, and that order is only changed if a larger digit
places the integer into a different bucket on a later iteration. This allows for sorting without using any comparison
operators, because once a number runs out of digits, it will always be placed into the 0 bucket for each subsequent
iteration. Larger numbers that still have digits will continue to be placed into buckets, eventually ending up to
the right of the smaller numbers once placed into a bucket 1-9. For numbers with the same amount of digits, they
will be sorted by the bucket placement and their preserved relative order to numbers in the same bucket.</p>

<p>The 10^d offset doesn't impact the results of this radix sort because the outer loop only goes from 0 to d-1,
so the 10^d value isn't ever processed, and even if it was, every number would go in the same bucket of 1, which
wouldn't change the ordering at all.</p>

<p>For the input files, I again used the random module to populate input files of small, medium, and large sizes
with positive integers ranging from 1-4 digits (varies between each file size). My repeating file is 15 lines, the
same size as the small file. These files are named radix_*.txt (small, repeat, medium, large)</p>

### Problem 3
<p>For the men's preferences and the women's rankings, I used a nested dictionary for both of them. The dictionaries
map the name of the individual whose preferences we are accessing to another dictionary which maps the names of members
of the opposite sex to integer rankings based on the aforementioned individual's preferences, where 0 is the most preferred
and n-1 is the least preferred. I did it this way because I realized that looping through the women's rankings lists each
time I needed to compare two men's ranks would be very costly time-wise, so using this nested dictionary structure allows for
much quicker lookup of those rankings. The men's preferences didn't really need to be set up in the same structure, since with
men as the proposers, I don't need to compare women's rankings to each other. However, I decided to leave it as-is since it
works fine and would allow for matchings to be made with women as the proposers and men as the receivers, if ever desired.</p>

<p>For the final matches, I used a dictionary of women's names to the men's names that each woman is paired with for
quick access to the pairing given the woman's name. For the list of unmatched men, I used a Python list that acted as a
queue, where I called the pop() function at index 0 whenever extracting a man from the list. When a man is ejected
from a pairing due to having a lower ranking on his matching's priority than the most recently dequeued man, the former is
sent to the back of the queue for processing at a later time.</p>

<p>This algorithm processes men one at a time from the queue, looping through the women in order of most preferred to least preferred
by the current man and checking if there is a woman who either isn't matched or prefers the current man to the man she is matched with
at the moment. If either case is true, the current man is matched with that woman, and if a man was ejected, he is processed later in the 
queue to find a better match. This guarantees a stable final matching because of two things: 1.) iterating through the women by rank order 
makes it so that a man is matched with the best option available at the time, and 2.) switching men out when a more preferred man shows up 
based on the woman's rankings makes it so that the woman is given her highest priority match among the men that haven't already been chosen 
by another woman with high preference. So, there should never be a blocking pair because of the way this algorithm can change up
current matches to suit the woman's preferences and iterate through the women in a way that considers the man's preferences.</p>

<p>In regards to processing the input, I included multiple error conditions to check for invalid file input such as the first non-blank line
not being a positive integer, repeated names, incorrect amounts of men or women, empty files, and too many lines in the file. If any of these
are triggered, then the stable matching algorithm does not run.</p>

## Notable Aspects

### Problem 1
The only really notable thing is my pivot choice for Quick Sort, which is just the element at the highest index in the current
portion of the list to be partitioned.

### Problem 2

<p>My 10^d normalization of all the numbers is the most notable thing, even though its effectiveness with this particular solution is
questionable. If I were to implement a string-based solution, this method would help much more.</p>


### Problem 3
<p>The most notable aspect is how I decided to store the input rankings of men and women. Iterating over and over
whenever I'd need to compare men's rankings to each other would be horribly inefficient, so I opted to make the rankings
easily accessible via lookup in each nested dictionary of men and women. Perhaps I didn't need to nest the men's dictionary
since I never compare women's rankings to each other, but I guess things are consistent this way and could work if the men's
rankings were prioritized over the women's.</p>

## How to run

### Problem 1
    python insertionSort.py < (input file)
    python mergeSort.py < (input file)
    python quickSort.py < (input file)
        To use the text files in the test_files directory, use the following (replacing the file names as needed):
            python (sort program of choice) < test_files\sort_small.txt

### Problem 2
    python radixSort.py < (input file)
        To use the text files in the test_files directory, use the following (replacing the file name as needed):
            python radixSort.py < test_files\radix_small.txt

### Problem 3
    python stableMatching.py < (input file)
        To use the text files in the test_files directory, use the following (replacing the file name as needed):
            python stableMatching.py < test_files\marriage_hundred.txt
