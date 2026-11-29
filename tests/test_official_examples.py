"""Replay public LeetCode examples against standalone solutions with judge-style adapters.

The expected values are extracted from the saved official statements. Cases with
multiple valid answers are checked against their contract rather than a fixed order.
No network requests or hidden-judge submissions occur in this suite.
"""
from __future__ import annotations

from collections import deque
from copy import deepcopy
from html import unescape
import importlib.util
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'data/manifest.json').read_text())
UNORDERED_ROWS = {'3sum', 'permutations', 'combinations', 'combination-sum'}
UNORDERED_STRINGS = {'letter-combinations-of-a-phone-number', 'generate-parentheses', 'word-search-ii'}


def load_solution(slug: str):
    name = 'official_' + slug.replace('-', '_')
    spec = importlib.util.spec_from_file_location(name, ROOT / 'solutions' / (slug.replace('-', '_') + '.py'))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def extract_outputs(content: str) -> list:
    text = unescape(re.sub(r'<[^>]*>', '', content)).replace('\xa0', ' ')
    outputs = []
    for match in re.finditer(r'\bOutput\s*:?\s*', text):
        rest = text[match.end():].lstrip()
        try:
            output, _ = json.JSONDecoder().raw_decode(rest)
            outputs.append(output)
        except json.JSONDecodeError:
            # The next-pointer serializer uses # as a level sentinel.
            if rest.startswith('[') and '#' in rest.split('\n')[0]:
                outputs.append(json.loads(rest.split('\n')[0].replace('#', '"#"')))
    return outputs


def make_list(values: list, node_class):
    head = None
    for value in reversed(values):
        head = node_class(value, head)
    return head


def list_values(head) -> list:
    values = []
    seen = set()
    while head is not None:
        if id(head) in seen:
            raise AssertionError('Unexpected cycle in output list')
        seen.add(id(head))
        values.append(head.val)
        head = head.next
    return values


def make_tree(values: list, node_class):
    if not values:
        return None
    root = node_class(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        node = queue.popleft()
        for attribute in ('left', 'right'):
            if index == len(values):
                break
            value = values[index]
            index += 1
            if value is not None:
                child = node_class(value)
                setattr(node, attribute, child)
                queue.append(child)
    return root


def tree_values(root) -> list:
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
        else:
            result.append(node.val)
            queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


def find_node(root, value):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == value:
            return node
        stack.extend((node.left, node.right))
    raise AssertionError('Example references a nonexistent node')


def make_random_list(values, node_class):
    nodes = [node_class(value) for value, _ in values]
    for index, (_, random_index) in enumerate(values):
        nodes[index].next = nodes[index + 1] if index + 1 < len(nodes) else None
        nodes[index].random = nodes[random_index] if random_index is not None else None
    return nodes[0] if nodes else None


def check_quad(test, root, grid):
    def expand(node, row, col, size):
        if node.isLeaf:
            for r in range(row, row + size):
                for c in range(col, col + size):
                    test.assertEqual(int(node.val), grid[r][c])
            return
        half = size // 2
        for child, dr, dc in ((node.topLeft, 0, 0), (node.topRight, 0, half), (node.bottomLeft, half, 0), (node.bottomRight, half, half)):
            expand(child, row + dr, col + dc, half)
    expand(root, 0, 0, len(grid))


class OfficialExampleTests(unittest.TestCase):
    def test_public_examples(self):
        self.examples_run = 0
        for item in MANIFEST:
            slug = item['slug']
            with self.subTest(problem=slug):
                module = load_solution(slug)
                raw = json.loads((ROOT / f'data/raw/{slug}.json').read_text())
                metadata = json.loads(raw['metaData'])
                outputs = extract_outputs(raw['content'])
                input_lines = raw['exampleTestcases'].splitlines()
                stride = 2 if metadata.get('systemdesign') else len(metadata.get('params', []))
                self.assertGreater(stride, 0, slug)
                self.assertEqual(len(input_lines) % stride, 0, slug)
                examples = [input_lines[index:index + stride] for index in range(0, len(input_lines), stride)]
                self.assertEqual(len(examples), len(outputs), f'{slug}: output parser/example count mismatch')
                for example_index, (lines, expected) in enumerate(zip(examples, outputs)):
                    with self.subTest(problem=slug, example=example_index + 1):
                        values = [json.loads(line) for line in lines]
                        self.run_example(slug, module, metadata, values, expected)
                        self.examples_run += 1
        self.assertGreaterEqual(self.examples_run, 300)

    def run_example(self, slug, module, metadata, values, expected):
        if metadata.get('systemdesign'):
            operations, arguments = values
            constructor_args = list(arguments[0])
            if slug == 'binary-search-tree-iterator':
                constructor_args[0] = make_tree(constructor_args[0], module.TreeNode)
            instance = getattr(module, metadata['classname'])(*constructor_args)
            actual = [None]
            current_members = set()
            for method, args in zip(operations[1:], arguments[1:]):
                result = getattr(instance, method)(*args)
                if slug == 'insert-delete-getrandom-o1':
                    if method == 'insert':
                        current_members.add(args[0])
                    elif method == 'remove':
                        current_members.discard(args[0])
                    elif method == 'getRandom':
                        self.assertIn(result, current_members)
                        result = expected[len(actual)]
                actual.append(result)
            self.assertEqual(actual, expected)
            return
        arguments = deepcopy(values)
        node_class = getattr(module, 'TreeNode', getattr(module, 'Node', None))
        for index, parameter in enumerate(metadata['params']):
            if parameter['type'] == 'TreeNode':
                arguments[index] = make_tree(values[index], node_class)
            elif parameter['type'] == 'ListNode' and slug != 'copy-list-with-random-pointer':
                arguments[index] = make_list(values[index], module.ListNode)
            elif parameter['type'] == 'ListNode[]':
                arguments[index] = [make_list(items, module.ListNode) for items in values[index]]
        if slug == 'linked-list-cycle':
            if values[1] >= 0:
                nodes = []
                node = arguments[0]
                while node:
                    nodes.append(node)
                    node = node.next
                nodes[-1].next = nodes[values[1]]
            arguments = arguments[:1]
        elif slug == 'copy-list-with-random-pointer':
            arguments[0] = make_random_list(values[0], module.Node)
        elif slug == 'lowest-common-ancestor-of-a-binary-tree':
            arguments[1:] = [find_node(arguments[0], value) for value in values[1:]]
        elif slug == 'clone-graph':
            nodes = [module.Node(index + 1) for index in range(len(values[0]))]
            for node, neighbors in zip(nodes, values[0]):
                node.neighbors = [nodes[index - 1] for index in neighbors]
            arguments = [nodes[0] if nodes else None]
        result = getattr(module.Solution(), metadata['name'])(*arguments)
        if slug in {'remove-element', 'remove-duplicates-from-sorted-array', 'remove-duplicates-from-sorted-array-ii'}:
            self.assertEqual(result, expected)
            wanted = [value for value in values[0] if value != values[1]] if slug == 'remove-element' else list(dict.fromkeys(values[0])) if slug == 'remove-duplicates-from-sorted-array' else [value for index, value in enumerate(values[0]) if index < 2 or value != values[0][index - 2]]
            if slug == 'remove-element':
                self.assertCountEqual(arguments[0][:result], wanted)
            else:
                self.assertEqual(arguments[0][:result], wanted)
        elif slug == 'find-peak-element':
            self.assertTrue(0 <= result < len(values[0]))
            self.assertTrue(result == 0 or values[0][result] > values[0][result - 1])
            self.assertTrue(result == len(values[0]) - 1 or values[0][result] > values[0][result + 1])
        elif slug == 'longest-palindromic-substring':
            self.assertEqual(result, result[::-1])
            self.assertIn(result, values[0])
            self.assertEqual(len(result), len(expected))
        elif slug == 'course-schedule-ii':
            if not expected:
                self.assertEqual(result, [])
            else:
                self.assertEqual(sorted(result), list(range(values[0])))
                rank = {course: index for index, course in enumerate(result)}
                self.assertTrue(all(rank[prerequisite] < rank[course] for course, prerequisite in values[1]))
        elif slug == 'group-anagrams':
            self.assertEqual(sorted(sorted(group) for group in result), sorted(sorted(group) for group in expected))
        elif slug in UNORDERED_ROWS:
            self.assertEqual(sorted(result), sorted(expected))
        elif slug in UNORDERED_STRINGS or slug == 'substring-with-concatenation-of-all-words':
            self.assertEqual(sorted(result), sorted(expected))
        elif slug == 'two-sum':
            self.assertEqual(len(result), 2)
            self.assertNotEqual(*result)
            self.assertEqual(sum(values[0][index] for index in result), values[1])
        elif slug == 'lowest-common-ancestor-of-a-binary-tree':
            self.assertEqual(result.val, expected)
        elif slug == 'copy-list-with-random-pointer':
            nodes = []
            node = result
            while node:
                nodes.append(node)
                node = node.next
            positions = {node: index for index, node in enumerate(nodes)}
            self.assertEqual([[node.val, positions.get(node.random)] for node in nodes], expected)
            original = arguments[0]
            for node in nodes:
                self.assertIsNot(node, original)
                original = original.next
        elif slug == 'clone-graph':
            if result is None:
                self.assertEqual(expected, [])
            else:
                seen = {result.val: result}
                queue = deque([result])
                while queue:
                    node = queue.popleft()
                    self.assertIsNot(node, nodes[node.val - 1])
                    for neighbor in node.neighbors:
                        if neighbor.val not in seen:
                            seen[neighbor.val] = neighbor
                            queue.append(neighbor)
                self.assertEqual([sorted(neighbor.val for neighbor in seen[index].neighbors) for index in sorted(seen)], expected)
        elif slug == 'construct-quad-tree':
            check_quad(self, result, values[0])
        elif slug == 'populating-next-right-pointers-in-each-node-ii':
            serialized = []
            queue = deque([result] if result else [])
            while queue:
                level = list(queue)
                for index, node in enumerate(level):
                    self.assertIs(node.next, level[index + 1] if index + 1 < len(level) else None)
                for _ in range(len(level)):
                    node = queue.popleft()
                    serialized.append(node.val)
                    queue.extend(child for child in (node.left, node.right) if child)
                serialized.append('#')
            self.assertEqual(serialized, expected)
        elif slug == 'flatten-binary-tree-to-linked-list':
            node = arguments[0]
            serialized = []
            while node:
                self.assertIsNone(node.left)
                serialized.extend((node.val, None))
                node = node.right
            if serialized:
                serialized.pop()
            self.assertEqual(serialized, expected)
        elif slug == 'convert-sorted-array-to-binary-search-tree':
            def verify(node):
                if node is None:
                    return [], 0
                left, left_height = verify(node.left)
                right, right_height = verify(node.right)
                self.assertLessEqual(abs(left_height - right_height), 1)
                return left + [node.val] + right, 1 + max(left_height, right_height)
            self.assertEqual(verify(result)[0], values[0])
        elif metadata['return']['type'] == 'TreeNode':
            self.assertEqual(tree_values(result), expected)
        elif metadata['return']['type'] == 'ListNode':
            self.assertEqual(list_values(result), expected)
        elif metadata['return']['type'] == 'void':
            self.assertIsNone(result)
            self.assertEqual(arguments[metadata.get('output', {}).get('paramindex', 0)], expected)
        elif isinstance(expected, float):
            self.assertAlmostEqual(result, expected, places=5)
        else:
            self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()
