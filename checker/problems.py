"""Every practice problem: which function to call, how to compare the
answer, and the test cases.

The order of PROBLEMS is the learning path shown in the README.
"""

from dataclasses import dataclass, field
from typing import Any, Callable


# --------------------------------------------------------------------------
# Node classes and converters, so test cases can be written as plain lists
# --------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def to_linked(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def with_cycle(values, pos):
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def from_linked(head):
    # A buggy reverse can leave a loop behind; stop instead of hanging.
    values = []
    while head is not None:
        if len(values) > 10_000:
            return "a list that never ends (your pointers made a loop)"
        values.append(head.val)
        head = head.next
    return values


def to_tree(level):
    """Build a tree from LeetCode's level-order list, where None = no node."""
    if not level:
        return None
    nodes = [None if v is None else TreeNode(v) for v in level]
    children = iter(nodes[1:])
    for node in nodes:
        if node is None:
            continue
        node.left = next(children, None)
        node.right = next(children, None)
    return nodes[0]


def show_linked(values):
    return " -> ".join(map(str, values)) if values else "empty list"


# --------------------------------------------------------------------------
# Problem description
# --------------------------------------------------------------------------

@dataclass
class Case:
    args: tuple
    expected: Any
    note: str = ""


def case(*args, out, note=""):
    return Case(args, out, note)


@dataclass
class Problem:
    id: str
    title: str
    difficulty: str
    leetcode: Any            # LeetCode number, or None for custom problems
    stage: str
    func: str                # function (or class) the practice file defines
    file: str                # file name inside practice/
    solutions: list          # solved reference files inside Haris/
    tutorial: str            # TUTORIAL.py section to read first
    cases: list
    # equal | unordered | inplace | k_prefix | ops
    mode: str = "equal"
    prepare: Callable = None  # case args -> real call args
    convert: Callable = None  # returned value -> plain value to compare
    show: Callable = None     # case args -> text shown in the report
    banned: dict = field(default_factory=dict)  # "Add" -> why it is banned


S1 = "1. Warm-up: one loop"
S2 = "2. Dictionaries (hash maps)"
S3 = "3. Two pointers"
S4 = "4. Stack"
S5 = "5. Running best"
S6 = "6. Sort, then one pass"
S7 = "7. Linked lists"
S8 = "8. Grids and strings"
S9 = "9. Bit tricks"
S10 = "10. Hard"

STAGES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10]


PROBLEMS = [
    # ---------------------------------------------------------------- 1
    Problem(
        "01", "Reverse String", "Easy", 344, S1,
        "reverse_string", "01_reverse_string.py",
        ["01-reverse-string.py", "01-reverse-string.cpp"],
        "12 (two pointers, shape A)",
        [
            case(list("hello"), out=list("olleh"), note="the example"),
            case(list("Hannah"), out=list("hannaH"), note="capital letters"),
            case(["a", "b"], out=["b", "a"], note="two items"),
            case(["x"], out=["x"], note="one item"),
            case(list("abcde"), out=list("edcba"), note="odd length"),
        ],
        mode="inplace",
    ),
    Problem(
        "09", "Best Time to Buy and Sell Stock", "Easy", 121, S1,
        "max_profit", "09_max_profit.py",
        ["09-max-profit.py"], "13 (running best)",
        [
            case([7, 1, 5, 3, 6, 4], out=5, note="the example"),
            case([7, 6, 4, 3, 1], out=0, note="price only falls: no profit"),
            case([5], out=0, note="one day"),
            case([1, 2], out=1, note="two days"),
            case([2, 4, 1], out=2, note="lowest price comes AFTER the best sale"),
            case([3, 3, 3], out=0, note="all the same"),
            case(list(range(50_000, 0, -1)), out=0,
                 note="big input: a loop inside a loop is too slow"),
        ],
    ),

    # ---------------------------------------------------------------- 2
    Problem(
        "04", "Least Frequent Character", "Easy", None, S2,
        "least_frequent", "04_least_frequent.py",
        ["04-min-freq.py"], "6 (Pattern A: counting)",
        [
            case("aaabbbbcddccffff", out="d", note="the example"),
            case("a", out="a", note="one character"),
            case("aabbc", out="c", note="answer at the end"),
            case("bbaa", out="b", note="tie: the one seen first wins"),
            case("abc", out="a", note="all tied"),
            case("aAa", out="A", note="'a' and 'A' are different characters"),
        ],
    ),
    Problem(
        "05", "Valid Anagram", "Easy", 242, S2,
        "is_anagram", "05_valid_anagram.py",
        ["05-valid-anagram.py"], "6 (Pattern A: counting)",
        [
            case("anagram", "nagaram", out=True, note="the example"),
            case("rat", "car", out=False, note="different letters"),
            case("a", "ab", out=False, note="different lengths"),
            case("aacc", "ccac", out=False, note="same letters, different counts"),
            case("", "", out=True, note="both empty"),
            case("listen", "silent", out=True),
        ],
    ),
    Problem(
        "06", "Two Sum", "Easy", 1, S2,
        "two_sum", "06_two_sum.py",
        ["06-2sum.py"], "6 (Pattern B: have I seen it?)",
        [
            case([2, 7, 11, 15], 9, out=[0, 1], note="the example"),
            case([3, 2, 4], 6, out=[1, 2],
                 note="3 + 3 = 6, but you may not use the same position twice"),
            case([3, 3], 6, out=[0, 1], note="the same number at two positions"),
            case([-1, -2, -3, -4, -5], -8, out=[2, 4], note="negative numbers"),
            case([0, 4, 3, 0], 0, out=[0, 3], note="zeros"),
            case(list(range(1, 20_001)), 39_999, out=[19_998, 19_999],
                 note="big input: a loop inside a loop is too slow"),
        ],
        mode="unordered",
    ),
    Problem(
        "10", "Reverse and Encode Vowels", "Easy", None, S2,
        "encode", "10_encode.py",
        ["10-encode.py"], "6 (Pattern C: lookup table) and 4 (slicing)",
        [
            case("education", out="nuotecadi", note="the example"),
            case("bcd", out="dcb", note="no vowels"),
            case("aeiou", out="auoie", note="only vowels"),
            case("Hello World", out="dlruW ulliH", note="spaces and capitals"),
            case("AEIOU", out="UOIEA", note="capital vowels do NOT change"),
            case("", out="", note="empty string"),
        ],
    ),

    # ---------------------------------------------------------------- 3
    Problem(
        "29", "Valid Palindrome", "Easy", 125, S3,
        "is_palindrome", "29_valid_palindrome.py",
        ["29-valid-palindrome.py"], "5 (strings) and 12 (shape A)",
        [
            case("A man, a plan, a canal: Panama", out=True, note="the example"),
            case("race a car", out=False),
            case(" ", out=True, note="nothing left after cleaning: counts as True"),
            case("Madam", out=True, note="capital letters must be ignored"),
            case("0P", out=False, note="digits count as characters"),
            case("ab_a", out=True, note="'_' is not a letter or digit"),
            case("No 'x' in Nixon", out=True),
        ],
    ),
    Problem(
        "07", "Move Zeroes", "Easy", 283, S3,
        "move_zeroes", "07_move_zeroes.py",
        ["07-move-zeroes.py"], "12 (two pointers, shape B)",
        [
            case([0, 1, 0, 3, 12], out=[1, 3, 12, 0, 0], note="the example"),
            case([0], out=[0], note="one zero"),
            case([1, 2, 3], out=[1, 2, 3], note="no zeros"),
            case([0, 0, 1], out=[1, 0, 0], note="zeros at the start"),
            case([4, 0, 0, -1], out=[4, -1, 0, 0], note="negative number"),
        ],
        mode="inplace",
    ),
    Problem(
        "08", "Remove Duplicates from Sorted Array", "Easy", 26, S3,
        "remove_duplicates", "08_remove_duplicates.py",
        ["08-remove-duplicates.py"], "12 (two pointers, shape B)",
        [
            case([1, 1, 2], out=[1, 2], note="the example"),
            case([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], out=[0, 1, 2, 3, 4]),
            case([1], out=[1], note="one item"),
            case([1, 2, 3], out=[1, 2, 3], note="no duplicates"),
            case([-3, -3, -1, 0, 0], out=[-3, -1, 0], note="negative numbers"),
        ],
        mode="k_prefix",
    ),
    Problem(
        "20", "Container With Most Water", "Medium", 11, S3,
        "max_area", "20_most_water.py",
        ["20-most-water.py"], "12 (shape A) and 13 (running best)",
        [
            case([1, 8, 6, 2, 5, 4, 8, 3, 7], out=49, note="the example"),
            case([1, 1], out=1, note="two lines"),
            case([4, 3, 2, 1, 4], out=16, note="best is the two ends"),
            case([1, 2, 1], out=2),
            case([2, 3, 4, 5, 18, 17, 6], out=17, note="best is two tall lines side by side"),
        ],
    ),

    # ---------------------------------------------------------------- 4
    Problem(
        "11", "Valid Parentheses", "Easy", 20, S4,
        "is_valid", "11_valid_parentheses.py",
        ["11-valid-parenthesis.py"], "8 (stack, use 1)",
        [
            case("()", out=True, note="the example"),
            case("()[]{}", out=True),
            case("{[]}", out=True, note="nested"),
            case("(]", out=False, note="wrong type"),
            case("([)]", out=False, note="wrong order"),
            case("((", out=False, note="never closed"),
            case(")", out=False, note="closer with an empty stack"),
        ],
    ),
    Problem(
        "18", "Flatten a Nested List", "Medium", None, S4,
        "flatten", "18_flatten.py",
        ["18-flatten-nested-array.py"], "8 (stack, use 2)",
        [
            case([1, [2, 3], [4, [5, [6]], 7, 8, [9, 10]]],
                 out=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], note="the example"),
            case([1, 2, 3], out=[1, 2, 3], note="already flat"),
            case([], out=[], note="empty list"),
            case([[[]]], out=[], note="only empty lists inside"),
            case([[1], [[2]], [[[3]]]], out=[1, 2, 3], note="deeper each time"),
            case([[], [1, []], 2], out=[1, 2], note="empty lists mixed in"),
        ],
    ),

    # ---------------------------------------------------------------- 5
    Problem(
        "17", "Maximum Subarray", "Medium", 53, S5,
        "max_subarray", "17_max_subarray.py",
        ["17-max-subarray.py"], "13 (running best, Kadane)",
        [
            case([-2, 1, -3, 4, -1, 2, 1, -5, 4], out=6, note="the example"),
            case([1], out=1, note="one number"),
            case([5, 4, -1, 7, 8], out=23, note="best is everything"),
            case([-3, -1, -2], out=-1, note="all negative: starting at 0 is wrong"),
            case([2, -1, 2], out=3, note="worth crossing a negative"),
        ],
    ),
    Problem(
        "21", "Product of Array Except Self", "Medium", 238, S5,
        "product_except_self", "21_product_except_self.py",
        ["21-product-of-array.py"], "9 (counting down with range)",
        [
            case([1, 2, 3, 4], out=[24, 12, 8, 6], note="the example"),
            case([-1, 1, 0, -3, 3], out=[0, 0, 9, 0, 0], note="one zero"),
            case([0, 0], out=[0, 0], note="two zeros"),
            case([2, 3], out=[3, 2], note="two numbers"),
            case([0, 4, 5], out=[20, 0, 0], note="zero at the start"),
        ],
        banned={"Div": "division is not allowed in this problem",
                "FloorDiv": "division is not allowed in this problem"},
    ),

    # ---------------------------------------------------------------- 6
    Problem(
        "02", "Sort Intervals by Start", "Easy", None, S6,
        "sort_by_start", "02_sort_by_start.py",
        ["02-sort-by-start-time.py"], "3 (sort with key=)",
        [
            case([[1, 3], [8, 10], [2, 6], [15, 18]],
                 out=[[1, 3], [2, 6], [8, 10], [15, 18]], note="the example"),
            case([[5, 6], [3, 4], [1, 2]], out=[[1, 2], [3, 4], [5, 6]],
                 note="fully reversed"),
            case([[1, 2], [3, 4]], out=[[1, 2], [3, 4]], note="already sorted"),
            case([[4, 9]], out=[[4, 9]], note="one interval"),
            case([], out=[], note="empty list"),
            case([[2, 3], [-1, 0], [0, 5]], out=[[-1, 0], [0, 5], [2, 3]],
                 note="negative start"),
        ],
    ),
    Problem(
        "19", "Merge Intervals", "Medium", 56, S6,
        "merge", "19_merge_intervals.py",
        ["19-merge-intervals.py"], "3 (sort with key=) and 9",
        [
            case([[1, 3], [2, 6], [8, 10], [15, 18]],
                 out=[[1, 6], [8, 10], [15, 18]], note="the example"),
            case([[1, 4], [4, 5]], out=[[1, 5]], note="touching intervals merge"),
            case([[1, 4], [2, 3]], out=[[1, 4]], note="one inside the other"),
            case([[1, 4]], out=[[1, 4]], note="one interval"),
            case([[8, 10], [1, 3], [2, 6]], out=[[1, 6], [8, 10]], note="not sorted"),
            case([[1, 4], [0, 4]], out=[[0, 4]], note="same end"),
        ],
    ),

    # ---------------------------------------------------------------- 7
    Problem(
        "12", "Reverse Linked List", "Easy", 206, S7,
        "reverse_list", "12_reverse_linked_list.py",
        ["12-reverse-linked-list.py"], "16 (linked lists)",
        [
            case([1, 2, 3, 4, 5], out=[5, 4, 3, 2, 1], note="the example"),
            case([1, 2], out=[2, 1], note="two nodes"),
            case([7], out=[7], note="one node"),
            case([], out=[], note="empty list (head is None)"),
        ],
        prepare=lambda values: (to_linked(values),),
        convert=from_linked,
        show=lambda values: "head = " + show_linked(values),
    ),
    Problem(
        "13", "Linked List Cycle", "Easy", 141, S7,
        "has_cycle", "13_linked_list_cycle.py",
        ["13-detect-cycle-linkedList.py"], "7 (sets) and 16",
        [
            case([3, 2, 0, -4], 1, out=True, note="the example"),
            case([1, 2], 0, out=True, note="last node points to the first"),
            case([1], 0, out=True, note="one node pointing at itself"),
            case([1, 2, 3, 4, 5], -1, out=False, note="no cycle"),
            case([1], -1, out=False, note="one node, no cycle"),
            case([], -1, out=False, note="empty list (head is None)"),
        ],
        prepare=lambda values, pos: (with_cycle(values, pos),),
        show=lambda values, pos: "head = " + show_linked(values) + (
            f", and the last node points back to index {pos}"
            if pos >= 0 else ", no cycle"),
    ),
    Problem(
        "14", "Delete the Middle Node", "Medium", 2095, S7,
        "delete_middle", "14_delete_middle.py",
        ["14-remove-middle-node.py", "15-delete-middle-node-function.py"],
        "16 (slow and fast pointers)",
        [
            case([1, 3, 4, 7, 1, 2, 6], out=[1, 3, 4, 1, 2, 6], note="the example"),
            case([1, 2, 3, 4], out=[1, 2, 4], note="even length: index 4 // 2 = 2"),
            case([10, 20, 30, 40, 50], out=[10, 20, 40, 50]),
            case([2, 1], out=[2], note="two nodes"),
            case([1], out=[], note="one node: the list becomes empty"),
        ],
        prepare=lambda values: (to_linked(values),),
        convert=from_linked,
        show=lambda values: "head = " + show_linked(values),
    ),

    # ---------------------------------------------------------------- 8
    Problem(
        "22", "Spiral Matrix", "Medium", 54, S8,
        "spiral_order", "22_spiral_matrix.py",
        ["22-spiral-matrix-traversal.py"], "17 (grids)",
        [
            case([[1, 2, 3], [4, 5, 6], [7, 8, 9]],
                 out=[1, 2, 3, 6, 9, 8, 7, 4, 5], note="the example"),
            case([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
                 out=[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7], note="wider than tall"),
            case([[1, 2, 3], [4, 5, 6]], out=[1, 2, 3, 6, 5, 4], note="two rows"),
            case([[1, 2, 3]], out=[1, 2, 3], note="one row"),
            case([[1], [2], [3]], out=[1, 2, 3], note="one column"),
            case([[1]], out=[1], note="one cell"),
        ],
    ),
    Problem(
        "24", "Number of Islands", "Medium", 200, S8,
        "num_islands", "24_number_of_islands.py",
        ["24-number-of-islands.py"], "17 (grids) and 8 (stack, use 2)",
        [
            case([["1", "1", "0", "0", "0"],
                  ["1", "1", "0", "0", "0"],
                  ["0", "0", "1", "0", "0"],
                  ["0", "0", "0", "1", "1"]], out=3, note="the example"),
            case([["1", "1", "1", "1", "0"],
                  ["1", "1", "0", "1", "0"],
                  ["1", "1", "0", "0", "0"],
                  ["0", "0", "0", "0", "0"]], out=1, note="one big island"),
            case([["1", "0", "1"],
                  ["0", "1", "0"],
                  ["1", "0", "1"]], out=5, note="diagonal cells do NOT connect"),
            case([["1", "0", "1"],
                  ["1", "0", "1"],
                  ["1", "1", "1"]], out=1, note="U shape: joined at the bottom"),
            case([["0"]], out=0, note="only water"),
            case([["1"]], out=1, note="one cell of land"),
        ],
    ),
    Problem(
        "23", "Palindromic Substrings", "Medium", 647, S8,
        "count_substrings", "23_palindromic_substrings.py",
        ["23-palindromic-substrings.py"], "12 (shape D) and 14 (nonlocal)",
        [
            case("abc", out=3, note="the example"),
            case("aaa", out=6, note="a, a, a, aa, aa, aaa"),
            case("a", out=1, note="one character"),
            case("abba", out=6, note="even-length palindromes"),
            case("racecar", out=10, note="odd-length palindromes"),
        ],
    ),

    # ---------------------------------------------------------------- 9
    Problem(
        "03", "Number of 1 Bits", "Easy", 191, S9,
        "count_ones", "03_count_ones.py",
        ["03-count-1.py"], "18 (bit operations)",
        [
            case(11, out=3, note="the example: 1011"),
            case(128, out=1, note="10000000"),
            case(0, out=0, note="zero"),
            case(255, out=8, note="11111111"),
            case(2147483645, out=30, note="a big number"),
        ],
    ),
    Problem(
        "16", "Reverse Bits", "Easy", 190, S9,
        "reverse_bits", "16_reverse_bits.py",
        ["16-reverse-bits.py"], "18 (bit operations)",
        [
            case(43261596, out=964176192, note="the example"),
            case(4294967293, out=3221225471, note="almost all 1s"),
            case(0, out=0, note="zero"),
            case(1, out=2147483648, note="lowest bit becomes the highest"),
            case(2147483648, out=1, note="highest bit becomes the lowest"),
        ],
    ),
    Problem(
        "25", "Sum of Two Integers", "Medium", 371, S9,
        "get_sum", "25_sum_without_plus.py",
        ["25-add.py"], "18 (bit operations)",
        [
            case(1, 2, out=3, note="the example"),
            case(2, 3, out=5),
            case(-2, 3, out=1, note="one negative"),
            case(-1, -1, out=-2, note="both negative"),
            case(0, 0, out=0, note="zeros"),
            case(1000, -1000, out=0, note="cancel out"),
        ],
        banned={"Add": "+ is not allowed in this problem",
                "Sub": "- between two numbers is not allowed in this problem"},
    ),

    # ---------------------------------------------------------------- 10
    Problem(
        "27", "Minimum Window Substring", "Hard", 76, S10,
        "min_window", "27_min_window.py",
        ["27-min-substring.py"], "6 (counting) and 12 (sliding window)",
        [
            case("ADOBECODEBANC", "ABC", out="BANC", note="the example"),
            case("a", "a", out="a", note="whole string"),
            case("a", "aa", out="", note="impossible: return empty string"),
            case("ab", "b", out="b"),
            case("bba", "ab", out="ba", note="answer at the end"),
            case("aa", "aa", out="aa", note="repeated letters in t"),
        ],
    ),
    Problem(
        "26", "Find Median from Data Stream", "Hard", 295, S10,
        "MedianFinder", "26_median_finder.py",
        ["26-stream-median.py"], "19 (heapq) and 15 (self.variables)",
        [
            case([("add", 1), ("add", 2), ("median",), ("add", 3), ("median",)],
                 out=[1.5, 2], note="the example"),
            case([("add", 5), ("median",)], out=[5], note="one number"),
            case([("add", 3), ("add", 1), ("add", 2), ("median",)], out=[2],
                 note="numbers do not arrive sorted"),
            case([("add", 10), ("add", 1), ("median",)], out=[5.5],
                 note="even count: average of the middle two"),
            case([("add", -1), ("median",), ("add", -2), ("median",),
                  ("add", -3), ("median",)], out=[-1, -1.5, -2],
                 note="negative numbers"),
            case([("add", 6), ("add", 10), ("add", 2), ("add", 6), ("add", 5),
                  ("median",)], out=[6], note="duplicates"),
        ],
        mode="ops",
    ),
    Problem(
        "28", "Binary Tree Maximum Path Sum", "Hard", 124, S10,
        "max_path_sum", "28_max_path_sum.py",
        ["28-binary-tree-maximum-path-sum.py"],
        "14 (recursion) and 15 (self.variables)",
        [
            case([1, 2, 3], out=6, note="the example: 2 -> 1 -> 3"),
            case([-10, 9, 20, None, None, 15, 7], out=42, note="15 -> 20 -> 7"),
            case([-3], out=-3, note="one negative node"),
            case([2, -1], out=2, note="skip the negative child"),
            case([-2, -1], out=-1, note="all negative: best is one node"),
            case([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], out=48,
                 note="7 -> 11 -> 4 -> 5 -> 8 -> 13"),
        ],
        prepare=lambda level: (to_tree(level),),
        show=lambda level: f"tree {level}  (level order, None = no node)",
    ),
]


BY_ID = {p.id: p for p in PROBLEMS}

# Haris/ has two files for Delete the Middle Node; both numbers find it.
ALIASES = {"15": "14"}
