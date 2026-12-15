# How to solve a problem so it passes the tests

Last time, the code for Two Sum, Palindrome and Frequency ran without errors,
but the test cases failed. That almost never means the idea was wrong. Most
of the time the code solved **a slightly different problem** from the one the
tests were checking. This page is about closing that gap.

---

## Part 1. Why code that runs can still fail the tests

The test platform does not read your code or look at what you print. It
**calls your function** with inputs you never see and compares what you
**return** with the right answer. If that one returned value differs in any way,
the test fails.

| # | The mistake | What it looks like | What the test sees |
|---|---|---|---|
| 1 | **Printing instead of returning** | `print(ans)` at the end | `None`, because nothing was returned |
| 2 | **Hard-coding the example** | `nums = [2, 7, 11, 15]` inside the function | The same answer for every test |
| 3 | **Wrong shape of answer** | `"Valid"` instead of `True`; `[[0, 1], [2, 4]]` instead of `[0, 1]`; the count instead of the character | A different type or shape counts as wrong |
| 4 | **Edge cases** | Works on the example, crashes on `[]` or `"A man, a plan..."` | An error, or a wrong answer on the hidden tests |
| 5 | **Changing the first line** | Renaming `two_sum` or its parameters | The function cannot be found or called |
| 6 | **In place vs returning** | Building a new list when the problem says "in place" | The original list, unchanged |
| 7 | **Too slow** | A loop inside a loop on 20,000 items | Time limit exceeded |

Likely ways these hit your last test (worth checking against what you remember):

- **Two Sum.** Returning all pairs (rule 3). Using the same position twice
  for `[3, 2, 4], 6`, which gives 3 + 3 (rule 4). A double loop timing out
  on a big hidden input (rule 7).
- **Palindrome.** Forgetting capitals and punctuation, so
  `"A man, a plan, a canal: Panama"` comes out False (rule 4). Printing
  `"Yes"` instead of returning `True` (rules 1 and 3).
- **Frequency.** Returning the count when the character was asked for, or the
  reverse (rule 3). Not deciding what happens on a tie (rule 4).

**The example is not the test.** Passing the example proves very little; the
hidden tests are mostly edge cases. That is why every practice problem here has
4 to 7 tests, and why `check.py` tells you which of these seven mistakes it
saw.

---

## Part 2. The paper method

Do this on paper before you type anything. It takes 5 to 10 minutes and
saves far more than that.

### Step 1. The in/out box (the most important step)

Write this box first, every time, before any idea about the solution:

```
IN:    nums = list of ints,  target = int
OUT:   list of 2 indexes, e.g. [0, 1]          RETURN it, don't print
RULES: exactly one answer · not the same index twice · any order
```

Five of the seven mistakes above are mistakes in this box, not in the logic.
If OUT says "True or False", you will not return "Valid". If RULES says "in
place", you will not build a new list. Copy OUT word for word from the
problem; this is where you checked the type and the shape.

### Step 2. Solve one example by hand, as a human

Forget code. Take the example and get the answer with your own head, slowly.
Then ask: **what did I just do?** That is usually the algorithm.

> Two Sum, `[2, 7, 11, 15]`, target 9. I looked at 2 and thought "I need a 7".
> Then I saw the 7 and remembered I had already seen a 2. So I need to
> *remember what I have seen*. That means a dictionary.

### Step 3. List the edge cases

Before coding, write down the inputs that could break you:

- empty (`[]`, `""`) · one item · two items
- all the same · all negative · zeros
- the answer at the very start or the very end
- capitals, spaces and punctuation in strings
- ties (two answers equally good: which one is wanted?)
- a huge input (is my idea one loop, or a loop inside a loop?)

Only keep the ones the problem allows. "nums has at least 1 item" crosses
out the empty case.

### Step 4. Plan in plain words, 3 to 6 lines

```
seen = empty dictionary   (number -> its index)
for each index i and number num:
    need = target - num
    if need is in seen: return [seen[need], i]
    put num in seen
```

If you cannot write the plan in words, you are not ready to write code. Go
back to step 2 with another example.

### Step 5. Code it on paper, then trace it

Write the real Python. Then **trace** it: run it by hand on an edge case from
step 3, one line at a time, with a table holding every variable after each
loop round:

```
[3, 2, 4], target 6
 i  num  need  need in seen?   seen after
 0   3    3    no              {3: 0}
 1   2    4    no              {3: 0, 2: 1}
 2   4    2    yes, at 1       -> return [1, 2]  ✓
```

This trace catches the "same position twice" bug. If `seen[num] = i` came
*before* the check, round 0 would find 3 in seen and return `[0, 0]`. Most bugs
show up within the first two rounds of a trace.

### Step 6. Check the box again

Read OUT from step 1. Does every path through your code end in a `return` of
exactly that type and shape? Then mark it: `python check.py paper 06`.

### What a finished page looks like

```
┌──────────────────────────────────────────────────────┐
│ 06 Two Sum                                           │
│ IN:  nums = list[int], target = int                  │
│ OUT: [i, j] list of 2 indexes          RETURN        │
│ RULES: one answer, not same index, any order         │
├──────────────────────────────────────────────────────┤
│ BY HAND: 2 needs 7 ... 7 needs 2, seen it -> [0,1]   │
│ IDEA: remember what I've seen -> dictionary          │
│ EDGES: [3,2,4],6 (not 3+3)   [3,3],6   big input     │
├──────────────────────────────────────────────────────┤
│ PLAN / CODE                                          │
│   seen = {}                                          │
│   for i, num in enumerate(nums):                     │
│       need = target - num                            │
│       if need in seen: return [seen[need], i]        │
│       seen[num] = i                                  │
├──────────────────────────────────────────────────────┤
│ TRACE [3,2,4],6   (table as above)   ✓               │
└──────────────────────────────────────────────────────┘
```

---

## Part 3. On the laptop

1. Type your paper code into the practice file. Do not change the first line
   (`def two_sum(nums, target):`).
2. Run `python check.py 06`.
3. If a test fails, **do not start changing code at random.** Read the failing
   case's input, expected and got. Trace *that input* through *your code* on
   paper. The line where your trace differs from what you expected is the bug.
4. If you are still stuck after one honest trace, ask Claude for a hint.

---

## Part 4. On the real test (Wamo Labs platform)

Before you write anything:
- Read the function's first line: its name, its parameters, and what it says
  it returns. That is your in/out box, already half written.
- It may be wrapped as `class Solution:` with `def twoSum(self, nums, target)`.
  That is the same function: leave `self` and the name exactly as given, and
  write your code inside it just as you did in `practice/`.
- Spend the first few minutes of each problem on steps 1 to 3 on rough paper.

Before you press submit:
- [ ] The first line is unchanged.
- [ ] No `input()` and no example data typed inside the function.
- [ ] Every path ends in `return`, of exactly the type the problem asks for.
- [ ] Debug `print`s are removed.
- [ ] Ran the given example. Then tried 2 edge cases from step 3 in the
      custom input box, if the platform has one.
- [ ] No `.pop()` or `[0]` on something that might be empty, and no `.next`
      on something that might be None.

If a hidden test fails and you cannot see why, go down the seven mistakes in
Part 1 in order. It is usually 1, 3 or 4.

If time is short: a simple correct solution beats a clever broken one. Get a
working version first, even a slow one, then improve it.
