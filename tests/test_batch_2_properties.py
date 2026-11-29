"""Deterministic differential checks for the highest-risk batch-two algorithms."""
from __future__ import annotations

from collections import deque
from fnmatch import fnmatchcase
from itertools import product
import random
import unittest

from test_batch_2 import load_namespace


class BatchTwoProperties(unittest.TestCase):
    def test_local_reversals_against_array_models(self):
        rng = random.Random(3107)
        group = load_namespace('reverse-nodes-in-k-group', 10)
        segment = load_namespace('reverse-linked-list-ii', 10)
        rotate = load_namespace('rotate-list', 10)
        for length in range(35):
            values = [rng.randrange(-4, 5) for _ in range(length)]
            for size in range(1, 9):
                expected = []
                for index in range(0, length, size):
                    chunk = values[index:index + size]
                    expected.extend(chunk[::-1] if len(chunk) == size else chunk)
                actual = group['Solution']().reverseKGroup(group['L'](values), size)
                self.assertEqual(group['V'](actual), expected)
            shift = rng.randrange(1000)
            actual = rotate['Solution']().rotateRight(rotate['L'](values), shift)
            count = shift % length if length else 0
            expected = values[-count:] + values[:-count] if count else values
            self.assertEqual(rotate['V'](actual), expected)
            if length:
                left, right = sorted([rng.randrange(length), rng.randrange(length)])
                expected = values[:left] + values[left:right + 1][::-1] + values[right + 1:]
                actual = segment['Solution']().reverseBetween(segment['L'](values), left + 1, right + 1)
                self.assertEqual(segment['V'](actual), expected)

    def test_traversal_reconstruction_random_shapes(self):
        rng = random.Random(927)
        first = load_namespace('construct-binary-tree-from-preorder-and-inorder-traversal', 10)
        second = load_namespace('construct-binary-tree-from-inorder-and-postorder-traversal', 10)
        for size in range(1, 70):
            nodes = [first['TreeNode'](value) for value in rng.sample(range(10000), size)]
            available = [nodes[0]]
            for node in nodes[1:]:
                parent = rng.choice(available)
                sides = [side for side in ('left', 'right') if getattr(parent, side) is None]
                setattr(parent, rng.choice(sides), node)
                available.append(node)
                if parent.left and parent.right:
                    available.remove(parent)
            preorder, inorder, postorder = [], [], []
            pending = [(nodes[0], 0)]
            while pending:
                node, stage = pending.pop()
                if stage == 0:
                    preorder.append(node.val)
                    pending.append((node, 1))
                    if node.left:
                        pending.append((node.left, 0))
                elif stage == 1:
                    inorder.append(node.val)
                    pending.append((node, 2))
                    if node.right:
                        pending.append((node.right, 0))
                else:
                    postorder.append(node.val)
            expected = first['B'](nodes[0])
            self.assertEqual(first['B'](first['Solution']().buildTree(preorder, inorder)), expected)
            self.assertEqual(second['B'](second['Solution']().buildTree(inorder, postorder)), expected)

    def test_maximum_tree_path_against_all_starts(self):
        rng = random.Random(943)
        namespace = load_namespace('binary-tree-maximum-path-sum', 10)
        for size in range(1, 35):
            nodes = [namespace['TreeNode'](rng.randrange(-20, 21)) for _ in range(size)]
            edges = {node: [] for node in nodes}
            for index in range(1, size):
                parent = nodes[(index - 1) // 2]
                setattr(parent, 'left' if index % 2 else 'right', nodes[index])
                edges[parent].append(nodes[index])
                edges[nodes[index]].append(parent)
            expected = float('-inf')
            for start in nodes:
                pending = [(start, None, start.val)]
                while pending:
                    node, previous, total = pending.pop()
                    expected = max(expected, total)
                    for neighbor in edges[node]:
                        if neighbor is not previous:
                            pending.append((neighbor, node, total + neighbor.val))
            self.assertEqual(namespace['Solution']().maxPathSum(nodes[0]), expected)

    def test_complete_tree_counts(self):
        namespace = load_namespace('count-complete-tree-nodes', 10)
        for size in range(256):
            root = namespace['T'](list(range(size)))
            self.assertEqual(namespace['Solution']().countNodes(root), size)

    def test_deep_trees_and_course_chains(self):
        length = 4000
        first = load_namespace('construct-binary-tree-from-preorder-and-inorder-traversal', 11)
        values = list(range(length))
        root = first['Solution']().buildTree(values, values)
        depth = load_namespace('maximum-depth-of-binary-tree', 11)
        self.assertEqual(depth['Solution']().maxDepth(root), length)
        symmetric = load_namespace('symmetric-tree', 11)
        self.assertFalse(symmetric['Solution']().isSymmetric(root))
        count = load_namespace('binary-tree-maximum-path-sum', 11)
        self.assertEqual(count['Solution']().maxPathSum(root), sum(values))
        second = load_namespace('construct-binary-tree-from-inorder-and-postorder-traversal', 11)
        rebuilt = second['Solution']().buildTree(values, values[::-1])
        equal = load_namespace('same-tree', 11)
        self.assertTrue(equal['Solution']().isSameTree(root, rebuilt))
        courses = load_namespace('course-schedule', 11)
        edges = [[index, index - 1] for index in range(1, length)]
        self.assertTrue(courses['Solution']().canFinish(length, edges))
        self.assertFalse(courses['Solution']().canFinish(length, edges + [[0, length - 1]]))

    def test_calculator_against_generated_integer_expressions(self):
        rng = random.Random(1247)
        namespace = load_namespace('basic-calculator', 12)
        def expression(depth):
            if depth == 0 or rng.randrange(4) == 0:
                value = str(rng.randrange(100))
                return '-' + value if rng.randrange(4) == 0 else value
            left, right = expression(depth - 1), expression(depth - 1)
            operator = rng.choice('+-')
            return '(' + left + operator + '(' + right + '))'
        for _ in range(300):
            source = expression(4)
            expected = eval(source, {'__builtins__': {}}, {})
            self.assertEqual(namespace['Solution']().calculate(source), expected, source)

    def test_weighted_union_find_against_latent_ratios(self):
        rng = random.Random(665)
        namespace = load_namespace('evaluate-division', 12)
        for size in range(2, 30):
            values = [rng.uniform(0.2, 20) for _ in range(size)]
            equations, ratios = [], []
            for index in range(1, size):
                parent = rng.randrange(index)
                equations.append([str(index), str(parent)])
                ratios.append(values[index] / values[parent])
            order = list(range(len(equations)))
            rng.shuffle(order)
            equations = [equations[index] for index in order]
            ratios = [ratios[index] for index in order]
            queries = [[str(left), str(right)] for left in range(size) for right in range(size)]
            actual = namespace['Solution']().calcEquation(equations, ratios, queries)
            for (left, right), answer in zip(queries, actual):
                self.assertAlmostEqual(answer, values[int(left)] / values[int(right)], places=8)

    def test_bidirectional_word_ladder_against_single_bfs(self):
        rng = random.Random(821)
        namespace = load_namespace('word-ladder', 12)
        universe = [''.join(chars) for chars in product('abc', repeat=3)]
        for _ in range(200):
            begin, end = rng.sample(universe, 2)
            words = rng.sample(universe, rng.randrange(1, len(universe) + 1))
            allowed = set(words)
            queue = deque([(begin, 1)])
            seen = {begin}
            expected = 0
            while end in allowed and queue:
                word, distance = queue.popleft()
                if word == end:
                    expected = distance
                    break
                for candidate in allowed:
                    if candidate not in seen and sum(a != b for a, b in zip(word, candidate)) == 1:
                        seen.add(candidate)
                        queue.append((candidate, distance + 1))
            self.assertEqual(namespace['Solution']().ladderLength(begin, end, words), expected)

    def test_board_trie_against_individual_word_dfs(self):
        rng = random.Random(2084)
        namespace = load_namespace('word-search-ii', 13)
        words = [''.join(chars) for size in range(1, 6) for chars in product('ab', repeat=size)]
        def exists(board, word):
            def visit(row, column, index, seen):
                if board[row][column] != word[index]:
                    return False
                if index == len(word) - 1:
                    return True
                seen = seen | {(row, column)}
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = row + dr, column + dc
                    if 0 <= nr < 2 and 0 <= nc < 3 and (nr, nc) not in seen:
                        if visit(nr, nc, index + 1, seen):
                            return True
                return False
            return any(visit(row, column, 0, set()) for row in range(2) for column in range(3))
        for _ in range(80):
            board = [[rng.choice('ab') for _ in range(3)] for _ in range(2)]
            original = [row.copy() for row in board]
            expected = {word for word in words if exists(board, word)}
            self.assertEqual(set(namespace['Solution']().findWords(board, words)), expected)
            self.assertEqual(board, original)

    def test_glob_trie_against_word_scan(self):
        rng = random.Random(912)
        namespace = load_namespace('design-add-and-search-words-data-structure', 14)
        words = [''.join(chars) for size in range(1, 5) for chars in product('ab', repeat=size)]
        dictionary = namespace['WordDictionary']()
        chosen = rng.sample(words, 15)
        for word in chosen:
            dictionary.addWord(word)
        for _ in range(300):
            pattern = ''.join(rng.choice('ab.*') for _ in range(rng.randrange(1, 7)))
            expected = any(fnmatchcase(word, pattern.replace('.', '?')) for word in chosen)
            self.assertEqual(namespace['glob_word_search'](dictionary, pattern), expected, pattern)

    def test_random_pointer_copy_preserves_identity_structure(self):
        rng = random.Random(722)
        namespace = load_namespace('copy-list-with-random-pointer', 15)
        for length in range(1, 40):
            nodes = [namespace['Node'](rng.randrange(4)) for _ in range(length)]
            for index, node in enumerate(nodes):
                node.next = nodes[index + 1] if index + 1 < length else None
                node.random = rng.choice(nodes + [None])
            random_targets = [nodes.index(node.random) if node.random else None for node in nodes]
            copied = namespace['Solution']().copyRandomList(nodes[0])
            clones = []
            while copied:
                clones.append(copied)
                copied = copied.next
            self.assertEqual(len(clones), length)
            self.assertTrue(set(nodes).isdisjoint(clones))
            for index, (original, clone) in enumerate(zip(nodes, clones)):
                self.assertEqual(original.val, clone.val)
                target = random_targets[index]
                self.assertIs(clone.random, clones[target] if target is not None else None)
                self.assertIs(original.next, nodes[index + 1] if index + 1 < length else None)
                self.assertIs(original.random, nodes[target] if target is not None else None)


if __name__ == '__main__':
    unittest.main()
