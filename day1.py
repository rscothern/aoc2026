#! /usr/bin/python3
from collections import defaultdict
from typing import List

import heapq

def heapify_ids(filename: str) -> List[int]:
    ids = defaultdict(int)
    with open(filename, "r") as f:
        for line in f.readlines():
            ids[int(line.strip())] += 1

    heap = []
    for id, count in ids.items():
        heapq.heappush(heap, (count, id))

    return heap

def day1_part1(filename: str) -> int:
    heap = heapify_ids(filename)

    total = 1
    largest = heapq.nlargest(3, heap)
    for _, id in largest:
        total *= id

    return total

def day1_part2(filename: str) -> int:
    heap = heapify_ids(filename)

    total = 1
    smallest = heapq.nsmallest(3, heap)
    for _, id in smallest:
        total *= id

    return total

def main():
    input_filename = "day1_input.txt"
    largest_product = day1_part1(input_filename)
    print(largest_product)

    smallest_product = day1_part2(input_filename)
    print(smallest_product)

if __name__ == "__main__":
    main()
