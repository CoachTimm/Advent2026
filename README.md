# Advent of Code Day 1 helper

See [REQUIREMENTS_DAYS_1-8.md](REQUIREMENTS_DAYS_1-8.md) for a consolidated
summary of the requirements for Days 1–8.

## Run a day from the combined launcher

The combined launcher uses `dayN.txt` in the current directory and runs Part 1
by default. Use `-p 2` to run Part 2:

```sh
python3 adventAll8.py -d 2
python3 adventAll8.py -d 2 -p 2
```

Options supported by an individual day's script can also be passed through,
for example:

```sh
python3 adventAll8.py -d 1 --top 5
```

This dependency-free command-line app selects the most frequent IDs from a
list of integers, then reports their sum and product. Ties in frequency retain
the IDs' first-appearance order.

## Run

Save IDs in a text file, one per line or separated by spaces/commas:

```text
57
57
55
```

Then run:

```sh
python3 day1.py day1.txt --top 3
```

The `--top` option defaults to `3`. The app always prints the selected IDs,
their frequencies, their sum, and their product. If no input file is provided,
the app reads from standard input:

```sh
cat input.txt | python3 day1.py --top 3
```

For use as a Python function, `sum_and_product([76, 57, 43])` returns
`(176, 186276)`, in sum-then-product order.

## Day 1, Part 2

Part 2 selects the least frequent IDs and reports their product:

```sh
python3 day1_part2.py day1.txt --count 3
```

The `--count` option defaults to `3`. Ties in frequency retain the IDs'
first-appearance order. The sample's three least frequent IDs are `55`, `45`,
and `78`, whose product is `193050`.

## Day 2

Day 2 calculates how far the robot travels while following a program of
waypoint colors (`r`, `o`, `y`, `g`, `b`, and `v`). Run it with the puzzle
input file:

```sh
python3 day2.py day2.txt
```

The program can also be piped to standard input. For example,
`python3 day2.py` reads instructions from the terminal until end-of-file.

### Day 2, Part 2

Part 2 rearranges the available instructions by repeatedly choosing the color
that moves the robot furthest from its current waypoint:

```sh
python3 day2_part2.py day2.txt
```

The app prints the rearranged program and its total distance.

## Day 3

Day 3 counts grid-aligned squares whose four corner cells contain trees:

```sh
python3 day3.py day3.txt
```

The map uses `#` for trees and `.` for ground. The app prints the total number
of squares.

### Day 3, Part 2

Part 2 includes squares at any rotation:

```sh
python3 day3_part2.py day3.txt
```

The app prints the total number of squares whose four corners contain trees.

## Day 4

Day 4 finds the shortest repeating printer instruction sequence compatible
with each damaged barcode (`?` can be any color):

```sh
python3 day4.py day4.txt
```

The app prints the total instruction count across all barcodes.

### Day 4, Part 2

Part 2 treats the entire multiline input as one barcode:

```sh
python3 day4_part2.py day4.txt
```

The app removes whitespace between lines and prints the minimum instruction
count for the resulting barcode.

## Day 5

Day 5 sums the distinct microwave values reachable in up to three button
presses:

```sh
python3 day5.py day5.txt
```

Button labels use brackets, such as `[9]`, `[*9]`, `[/2]`, `[1->9]`, `[oct]`,
and `[bksp]`. Use `--presses N` to change the press limit.

### Day 5, Part 2

Part 2 explores every distinct value reachable with any number of presses,
with the display limited to four digits:

```sh
python3 day5_part2.py day5.txt
```

An operation that would produce a value above `9999` has no effect.

## Day 6

Day 6 finds the ID of the middle light in the square-grid connection graph:

```sh
python3 day6.py day6.txt
```

Each line lists a light and its connected neighbors. Connections are treated
as undirected.

### Day 6, Part 2

Part 2 uses the coordinates for lights 1, 2, and 3 from the puzzle to locate
light 2026:

```sh
python3 day6_part2.py day6.txt
```

The app prints the target light's `x,y` coordinates.

## Day 7

Day 7 resolves the `SHOVEL` coordinates from absolute, offset, and midpoint
instructions:

```sh
python3 day7.py day7.txt
```

Location references may appear before their definitions; unrelated unresolved
instructions are ignored.

### Day 7, Part 2

Part 2 infers the coordinates of `X` from other instructions that reference it:

```sh
python3 day7_part2.py day7.txt
```

Inferences must agree when multiple independent instructions determine `X`.

## Day 8

Day 8 extends a seed string and extracts the password at the specified
one-based position:

```sh
python3 day8.py day8.txt
```

The input file contains `Seed`, `Password start`, and `Password length` fields.

For Part 2, the password start is increased by `100000000000000`:

```sh
python3 day8_part2.py day8.txt
```

Run the tests with:

```sh
python3 -m unittest
```
