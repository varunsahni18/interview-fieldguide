"""Compile C++17 originals and both extensions for study-plan problems 1–50."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from cpp_test_support import run_batch
if __name__ == '__main__':
    run_batch(1)
