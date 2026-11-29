"""Executable example and boundary scenarios for official plan positions 51–100.

Each scenario receives a newly imported standalone solution module. Extension
snippets are executed in their documented order, so explicitly shared helpers
and original node types are available exactly as the guide describes.
"""
from __future__ import annotations

import importlib.util
import json
from collections import deque
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / 'tests/batch_2_cases.json').read_text())


def load_namespace(slug: str, scenario: int) -> dict:
    path = ROOT / 'solutions' / (slug.replace('-', '_') + '.py')
    specification = importlib.util.spec_from_file_location(f'batch_2_{slug}_{scenario}', path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    namespace = module.__dict__

    def linked(values: list[int]):
        node_type = namespace.get('ListNode', namespace.get('Node'))
        head = None
        for value in reversed(values):
            head = node_type(value, head)
        return head

    def list_values(head):
        result = []
        seen = set()
        while head is not None:
            if head in seen:
                raise AssertionError('unexpected next-pointer cycle')
            seen.add(head)
            result.append(head.val)
            head = head.next
        return result

    def tree(values):
        if not values or values[0] is None:
            return None
        node_type = namespace.get('TreeNode', namespace.get('Node'))
        root = node_type(values[0])
        queue = deque([root])
        cursor = iter(values[1:])
        while queue:
            parent = queue.popleft()
            for side in ('left', 'right'):
                try:
                    value = next(cursor)
                except StopIteration:
                    return root
                if value is not None:
                    child = node_type(value)
                    setattr(parent, side, child)
                    queue.append(child)
        return root

    def breadth_values(root):
        if root is None:
            return []
        result = []
        queue = deque([root])
        seen = set()
        while queue:
            node = queue.popleft()
            result.append(None if node is None else node.val)
            if node is not None:
                if node in seen:
                    raise AssertionError('unexpected shared child or cycle')
                seen.add(node)
                queue.extend((node.left, node.right))
        while result and result[-1] is None:
            result.pop()
        return result

    def right_chain(root):
        result = []
        seen = set()
        while root:
            if root in seen or root.left is not None:
                raise AssertionError('flatten must produce an acyclic right-only chain')
            seen.add(root)
            result.append(root.val)
            root = root.right
        return result

    namespace.update(L=linked, V=list_values, T=tree, B=breadth_values, chain=right_chain)
    guide = json.loads((ROOT / 'data/guides' / f'{slug}.json').read_text())
    for variation in guide['variations']:
        exec(compile(variation['code'], f'{slug}:variation:{variation["name"]}', 'exec'), namespace)
    return namespace


class BatchTwoScenarios(unittest.TestCase):
    """Three original scenarios plus two extension scenarios for each problem."""


def make_scenario(slug: str, index: int, source: str):
    def scenario(self):
        namespace = load_namespace(slug, index)
        exec(compile(source, f'{slug}:scenario:{index}', 'exec'), namespace)
    return scenario


for problem_slug, scenarios in CASES.items():
    for scenario_index, scenario_source in enumerate(scenarios):
        kind = 'original' if scenario_index < 3 else 'variation'
        name = f'test_{problem_slug.replace("-", "_")}_{kind}_{scenario_index + 1}'
        setattr(BatchTwoScenarios, name, make_scenario(problem_slug, scenario_index, scenario_source))


if __name__ == '__main__':
    unittest.main()
