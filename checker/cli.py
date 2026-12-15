"""The commands behind check.py."""

import sys
import textwrap

from . import progress, runner
from .problems import ALIASES, BY_ID, PROBLEMS, STAGES

USAGE = """\
python check.py            show the learning path and what to do next
python check.py 06         run the tests on practice/06_two_sum.py
python check.py paper 06   mark 06 as solved on paper
python check.py done 06    mark 06 done without running the tests
python check.py todo 06    reset 06 to not started"""

MARK = {"todo": "[ ]", "paper": "[p]", "done": "[x]"}


def main(argv):
    sys.stdout.reconfigure(errors="replace")
    sys.dont_write_bytecode = True   # keep practice/ free of __pycache__

    if not argv:
        return show_path()
    if argv[0] in ("-h", "--help", "help"):
        print(USAGE)
        return 0
    if argv[0] in progress.STATUSES:
        if len(argv) != 2:
            print(USAGE)
            return 2
        return set_status(argv[1], argv[0])
    if len(argv) != 1:
        print(USAGE)
        return 2
    return test(argv[0])


def find(text):
    pid = text.strip().split("_")[0].split("-")[0].zfill(2)
    pid = ALIASES.get(pid, pid)
    if pid not in BY_ID:
        print(f"There is no problem {text!r}. Numbers: {', '.join(sorted(BY_ID))}")
        return None
    return BY_ID[pid]


def show_path():
    state = progress.load()
    done = sum(progress.status_of(state, p.id) == "done" for p in PROBLEMS)
    print(f"Progress: {done} / {len(PROBLEMS)} done.   [x] done  [p] on paper  [ ] not started\n")
    for stage in STAGES:
        print(stage)
        for p in PROBLEMS:
            if p.stage == stage:
                mark = MARK[progress.status_of(state, p.id)]
                print(f"   {mark} {p.id}  {p.title:<38} {p.difficulty}")
    upcoming = progress.next_up(state)
    if upcoming:
        print(f"\nNext up: {upcoming.id} {upcoming.title}")
        print(f"  1. Read TUTORIAL.py section {upcoming.tutorial}")
        print(f"  2. Solve it on paper (see HOW-TO-SOLVE.md), then: python check.py paper {upcoming.id}")
        print(f"  3. Type it into practice/{upcoming.file}, then: python check.py {upcoming.id}")
    return 0


def set_status(text, status):
    problem = find(text)
    if not problem:
        return 2
    state = progress.load()
    state[problem.id] = status
    progress.save(state)
    words = {"todo": "not started", "paper": "solved on paper", "done": "done"}
    print(f"{problem.id} {problem.title}: marked {words[status]}. README.md updated.")
    return 0


def test(text):
    problem = find(text)
    if not problem:
        return 2
    path = progress.ROOT / "practice" / problem.file
    level = problem.difficulty + (f", LeetCode {problem.leetcode}" if problem.leetcode else "")
    print(f"{problem.id}  {problem.title}  ({level})")
    print(f"    file: practice/{problem.file}\n")

    if not path.exists():
        print(f"practice/{problem.file} does not exist.")
        return 1

    report = runner.run(problem, path)
    if report.load_error:
        print(report.load_error)
        return 1
    if report.advice == "not written":
        print("Nothing written yet: the function is still just `pass`.")
        print("Solve it on paper first (HOW-TO-SOLVE.md), then type it in here.")
        return 1

    for rule in report.rule_errors:
        print(f"  RULE  {rule}")

    shown_hints = set()
    for r in report.results:
        label = {"pass": "PASS ", "fail": "FAIL ", "error": "ERROR", "timeout": "TIME "}[r.status]
        print(f"  {label} {r.number}  {r.note or 'a normal case'}")
        if r.status == "pass":
            continue
        print(f"           input     {r.shown_input}")
        print(f"           expected  {runner.short(r.expected)}")
        if r.status == "fail":
            print(f"           {r.got_label:<9} {runner.short(r.got)}")
        if r.status == "error":
            first, _, hint = r.hint.partition("\n          hint: ")
            print(f"           error     {first}")
        else:
            hint = r.hint
        if hint:
            # The same hint on every case buries the cases; say it once.
            text = "same as above" if hint in shown_hints else hint
            shown_hints.add(hint)
            print(textwrap.fill(text, width=88, initial_indent="           hint      ",
                                subsequent_indent=" " * 21))

    skipped = len(problem.cases) - len(report.results)
    print(f"\n  {report.passed} / {len(problem.cases)} passed"
          + (f" ({skipped} not run after the time-out)" if skipped else ""))

    state = progress.load()
    if report.all_passed:
        already = progress.status_of(state, problem.id) == "done"
        if not already:
            state[problem.id] = "done"
            progress.save(state)
        done = sum(progress.status_of(state, p.id) == "done" for p in PROBLEMS)
        print(f"\nAll tests passed. {problem.id} is marked done in README.md "
              f"({done} / {len(PROBLEMS)}).")
        upcoming = progress.next_up(state)
        if upcoming:
            print(f"Next up: {upcoming.id} {upcoming.title}  (TUTORIAL.py section {upcoming.tutorial})")
        return 0

    if report.rule_errors and report.passed == len(problem.cases):
        print("\nThe answers are right, but the solution breaks a rule of the problem (see RULE).")
        print("The test platform would reject it too. Find a way without that operator.")
    else:
        if report.advice:
            print(f"\n{report.advice}")
        print("\nNot passing yet. Take the first failing case and trace YOUR code on paper,")
        print("one line at a time, writing every variable down. Stuck? Ask Claude for a hint.")
        if progress.status_of(state, problem.id) == "done":
            print(f"({problem.id} stays marked done from an earlier pass.)")
    return 1
