"""Test a practice problem and keep the README progress bar up to date.

    python check.py            show the learning path and what to do next
    python check.py 06         run the tests on practice/06_two_sum.py
    python check.py paper 06   mark 06 as solved on paper
    python check.py done 06    mark 06 done without running the tests
    python check.py todo 06    reset 06 to not started
"""

import sys

from checker.cli import main

sys.exit(main(sys.argv[1:]))
