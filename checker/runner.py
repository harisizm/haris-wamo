"""Load a practice file, run its test cases, and explain each failure in
words a beginner can act on."""

import ast
import copy
import importlib.util
import io
import os
import sys
import threading
import traceback
from dataclasses import dataclass
from pathlib import Path

TIME_LIMIT = 2.0   # seconds per case; a correct answer here takes milliseconds


@dataclass
class CaseResult:
    number: int
    note: str
    shown_input: str
    status: str            # pass | fail | error | timeout
    expected: object = None
    got: object = None
    got_label: str = "got"
    hint: str = ""
    returned_none: bool = False
    printed: bool = False


@dataclass
class Report:
    load_error: str = ""
    rule_errors: list = None
    results: list = None
    advice: str = ""

    @property
    def passed(self):
        return sum(r.status == "pass" for r in self.results or [])

    @property
    def all_passed(self):
        return (not self.load_error and not self.rule_errors
                and self.results and self.passed == len(self.results))


class Shown(str):
    """A description printed as-is in the report, without repr() quotes."""

    def __repr__(self):
        return str(self)


def short(value, limit=90):
    text = repr(value)
    return text if len(text) <= limit else text[:limit - 5] + " ...]"


# --------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------

def load(path):
    """Import the practice file. Returns (module, error text)."""
    try:
        source = Path(path).read_text(encoding="utf-8-sig")
        compile(source, path, "exec")
    except SyntaxError as e:
        return None, (f"Python cannot read your file: {e.msg} on line {e.lineno}.\n"
                      f"    {(e.text or '').strip()}\n"
                      "Look for a missing colon, bracket or quote on that line or the one above.")

    spec = importlib.util.spec_from_file_location("practice_file", path)
    module = importlib.util.module_from_spec(spec)
    real_out, real_in = sys.stdout, sys.stdin
    sys.stdout, sys.stdin = io.StringIO(), io.StringIO()
    try:
        spec.loader.exec_module(module)
    except EOFError:
        return None, ("Your file calls input(). On this test the function receives its inputs\n"
                      "as arguments, so nothing is typed in. Remove input().")
    except Exception as e:
        return None, "Your file crashed while loading.\n    " + explain_error(e, path)
    finally:
        sys.stdout, sys.stdin = real_out, real_in
    return module, ""


def untouched(path, name):
    """True while the function (or every method of the class) is still just
    `pass`. Results can't tell: a blank in-place function already "passes"
    the cases where the list should stay as it is."""
    tree = ast.parse(Path(path).read_text(encoding="utf-8-sig"))

    def blank(body):
        return all(isinstance(stmt, ast.Pass)
                   or (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant))
                   for stmt in body)

    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return blank(node.body)
        if isinstance(node, ast.ClassDef) and node.name == name:
            methods = [n for n in node.body if isinstance(n, ast.FunctionDef)]
            return bool(methods) and all(blank(m.body) for m in methods)
    return False


def banned_ops(path, name, banned):
    """Find operators the problem forbids (e.g. + in Sum of Two Integers)."""
    if not banned:
        return []
    tree = ast.parse(Path(path).read_text(encoding="utf-8-sig"))
    found = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name == name:
            for inner in ast.walk(node):
                if isinstance(inner, (ast.BinOp, ast.AugAssign)):
                    op = type(inner.op).__name__
                    if op in banned:
                        found.append(f"line {inner.lineno}: {banned[op]}")
    return found


# --------------------------------------------------------------------------
# Errors and hints
# --------------------------------------------------------------------------

ERROR_HINTS = [
    (UnboundLocalError, "", "You change a variable from the outer function inside an inner one. "
                            "Add `nonlocal name` at the top of the inner function."),
    (IndexError, "pop from empty", "You called .pop() on an empty list. Check `if not stack:` "
                                   "before popping, and decide what an empty stack means."),
    (IndexError, "", "You read a position that does not exist. The last index is len(x) - 1, "
                     "and an empty list has no [0]."),
    (KeyError, "", "That key is not in the dictionary yet. Use d.get(key, 0), or check "
                   "`key in d` before reading d[key]."),
    (AttributeError, "NoneType", "You used .something on None. With linked lists and trees, "
                                 "check the node is not None before reading .next / .val."),
    (TypeError, "NoneType", "Something here is None. Often a helper that forgot `return`, or "
                            "`x = x.sort()` (sort() returns None)."),
    (TypeError, "positional argument", "The test calls the function with the inputs the problem "
                                       "describes. Did you change its name or parameters? "
                                       "Keep the first line exactly as given."),
    (RecursionError, "", "Your function keeps calling itself and never stops. It needs a base "
                         "case, such as `if not node: return 0`."),
    (NameError, "", "A name is not defined. Check the spelling, and that the variable gets a "
                    "value before this line runs."),
    (ZeroDivisionError, "", "You divided by zero. Check the case where the divisor can be 0."),
    (EOFError, "", "Your code calls input(). The function gets its inputs as arguments; "
                   "remove input()."),
]


def explain_error(error, path):
    where = ""
    target = os.path.normcase(os.path.abspath(path))
    frames = [f for f in traceback.extract_tb(error.__traceback__)
              if os.path.normcase(os.path.abspath(f.filename)) == target]
    if frames:
        where = f"  (line {frames[-1].lineno}: {(frames[-1].line or '').strip()})"
    text = f"{type(error).__name__}: {error}{where}"
    for kind, must_contain, hint in ERROR_HINTS:
        if isinstance(error, kind) and must_contain in str(error):
            return text + "\n          hint: " + hint
    return text


def type_name(value):
    return {bool: "True/False (bool)", int: "whole number (int)", float: "decimal (float)",
            str: "text (str)", list: "list", tuple: "tuple", type(None): "nothing (None)",
            dict: "dictionary", set: "set"}.get(type(value), type(value).__name__)


def answer_hint(expected, got):
    if type(expected) is not type(got) and not (
            isinstance(expected, (int, float)) and isinstance(got, (int, float))
            and not isinstance(got, bool)):
        hint = f"The answer must be a {type_name(expected)}; you returned a {type_name(got)}."
        if isinstance(expected, bool) and isinstance(got, str):
            hint += f" Return True or False, not the text {got!r}."
        return hint
    if (isinstance(expected, list) and isinstance(got, list) and got
            and isinstance(got[0], list) and not any(isinstance(e, list) for e in expected)):
        return (f"You returned a list inside a list ({short(got, 40)}). The answer is one "
                f"flat list, like {short(expected, 40)}.")
    if isinstance(expected, list) and isinstance(got, list) and len(expected) != len(got):
        def items(n):
            return f"{n} item" + ("" if n == 1 else "s")
        return f"Expected {items(len(expected))}; you returned {items(len(got))}."
    return ""


def same(expected, got):
    """Exact match, but a bool must be a bool and an int must not be 5.0."""
    if type(expected) in (bool, int, str) and type(got) is not type(expected):
        return False
    return expected == got


def close(expected, got):
    return (isinstance(got, (int, float)) and not isinstance(got, bool)
            and abs(expected - got) < 1e-6)


# --------------------------------------------------------------------------
# Running one case
# --------------------------------------------------------------------------

class ThreadOutput:
    """Stands in for sys.stdout. The main thread (the report) writes straight
    through; a test thread writes into its own buffer. A thread stuck in a
    loop that prints keeps running after its time-out, and without this it
    would flood the terminal and bury the report."""

    def __init__(self, real):
        self.real = real
        self.buffers = {}

    def write(self, text):
        thread = threading.current_thread()
        if thread is threading.main_thread():
            return self.real.write(text)
        buffer = self.buffers.get(thread)
        if buffer is not None and buffer.tell() < 10_000:
            buffer.write(text)
        return len(text)

    def flush(self):
        self.real.flush()

    def __getattr__(self, name):
        return getattr(self.real, name)


def run_with_limit(work):
    box = {}

    def target():
        try:
            box["value"] = work()
        except BaseException as e:   # noqa: BLE001 - report anything the student's code raises
            box["error"] = e

    if not isinstance(sys.stdout, ThreadOutput):
        sys.stdout = ThreadOutput(sys.stdout)
    thread = threading.Thread(target=target, daemon=True)
    captured = sys.stdout.buffers[thread] = io.StringIO()
    thread.start()
    thread.join(TIME_LIMIT)
    # Dropping the buffer silences the thread if it is still running.
    del sys.stdout.buffers[thread]
    if thread.is_alive():
        box["timeout"] = True
    box["printed"] = bool(captured.getvalue().strip())
    return box


def call(problem, module, args):
    if problem.mode == "ops":
        finder = getattr(module, problem.func)()
        answers = []
        for op in args[0]:
            if op[0] == "add":
                finder.add_num(op[1])
            else:
                answers.append(finder.find_median())
        return answers, args
    call_args = problem.prepare(*args) if problem.prepare else args
    return getattr(module, problem.func)(*call_args), call_args


def describe(problem, args):
    if problem.show:
        return problem.show(*args)
    if problem.mode == "ops":
        steps = [f"add_num({op[1]})" if op[0] == "add" else "find_median()" for op in args[0]]
        return "MedianFinder(), then " + ", ".join(steps)
    return f"{problem.func}({', '.join(short(a, 60) for a in args)})"


def run_case(problem, module, number, case, path):
    args = copy.deepcopy(case.args)
    result = CaseResult(number, case.note, describe(problem, case.args), "fail",
                        expected=case.expected)

    box = run_with_limit(lambda: call(problem, module, args))
    result.printed = box["printed"]
    if box.get("timeout"):
        result.status = "timeout"
        result.hint = (f"Took longer than {TIME_LIMIT:g} seconds. Either a while loop never "
                       "stops (check that something moves toward the stop condition), or the "
                       "idea is too slow for a big input (a loop inside a loop).")
        return result
    if "error" in box:
        result.status = "error"
        result.hint = explain_error(box["error"], path)
        return result

    got, call_args = box["value"]
    result.returned_none = got is None and problem.mode != "inplace"

    if problem.mode == "inplace":
        result.got, result.got_label = call_args[0], "nums now"
        if same(case.expected, call_args[0]):
            result.status = "pass"
        elif got == case.expected:
            result.hint = ("You returned the right list, but this problem wants the list you "
                           "were GIVEN to change (in place). Return nothing; edit nums itself.")
        return result

    if problem.mode == "k_prefix":
        nums = call_args[0]
        k = len(case.expected)
        result.expected = Shown(f"{k}, and nums starts with {case.expected}")
        result.got = got
        if isinstance(got, int) and not isinstance(got, bool):
            result.got = Shown(f"{got}, and nums starts with {nums[:got]}")
            if got == k and nums[:k] == case.expected:
                result.status = "pass"
        elif result.returned_none:
            result.hint = none_hint(result.printed)
        elif isinstance(got, list):
            result.hint = ("Return k, the NUMBER of unique values (an int). The unique values "
                           "themselves go at the front of nums.")
        else:
            result.hint = answer_hint(k, got)
        return result

    if problem.convert:
        # None is a real answer here: it means an empty linked list.
        got = problem.convert(got)
    result.got = got

    if problem.mode == "unordered":
        ok = (isinstance(got, (list, tuple)) and len(got) == len(case.expected)
              and sorted(got) == sorted(case.expected))
    elif problem.mode == "ops":
        ok = (isinstance(got, list) and len(got) == len(case.expected)
              and all(close(e, g) for e, g in zip(case.expected, got)))
    else:
        ok = same(case.expected, got)

    if ok:
        result.status = "pass"
    elif result.returned_none and not problem.convert:
        result.hint = none_hint(result.printed)
    else:
        result.hint = answer_hint(case.expected, got)
    return result


def none_hint(printed):
    if printed:
        return ("You PRINTED the answer instead of RETURNING it. The tests only see what "
                "the function returns: change print(answer) to return answer.")
    return "Your function returned nothing (None). Every path through it needs a `return`."


# --------------------------------------------------------------------------
# Running a whole problem
# --------------------------------------------------------------------------

def run(problem, path):
    report = Report(rule_errors=[], results=[])
    module, error = load(path)
    if error:
        report.load_error = error
        return report
    if not hasattr(module, problem.func):
        report.load_error = (f"Could not find `{problem.func}` in your file. Keep the name "
                             "exactly as it was given; the test calls it by that name.")
        return report

    if untouched(path, problem.func):
        report.advice = "not written"
        return report

    report.rule_errors = banned_ops(path, problem.func, problem.banned)

    for number, case in enumerate(problem.cases, 1):
        result = run_case(problem, module, number, case, path)
        report.results.append(result)
        if result.status == "timeout":
            # The stuck thread keeps running; later cases would only fight it for the CPU.
            break

    report.advice = overall_advice(problem, report.results)
    return report


def overall_advice(problem, results):
    failed = [r for r in results if r.status != "pass"]
    answers = [repr(r.got) for r in results if r.status in ("pass", "fail")]
    distinct_expected = {repr(c.expected) for c in problem.cases}
    if (failed and len(answers) >= 3 and len(set(answers)) == 1
            and len(distinct_expected) > 1 and problem.mode != "inplace"):
        return ("You return the same answer for every input. Is an example hard-coded "
                "inside the function? Use the parameters you were given.")
    return ""
