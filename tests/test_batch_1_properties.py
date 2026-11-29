"""Differential tests with independent small-instance reference algorithms."""
from __future__ import annotations
from collections import Counter
from itertools import product
import json
from pathlib import Path
import random
import unittest

ROOT = Path(__file__).resolve().parents[1]

def load(slug: str, extension: int | None = None) -> dict:
    namespace = {'__name__': 'property_' + slug.replace('-', '_')}
    path = ROOT / 'solutions' / (slug.replace('-', '_') + '.py')
    exec(compile(path.read_text(), str(path), 'exec'), namespace)
    if extension is not None:
        guide = json.loads((ROOT / 'data/guides' / (slug + '.json')).read_text())
        code = guide['variations'][extension]['code']
        exec(compile(code, slug + ':variation', 'exec'), namespace)
    return namespace

def strings(alphabet: str, maximum_length: int):
    for length in range(maximum_length + 1):
        for letters in product(alphabet, repeat=length):
            yield ''.join(letters)

class BatchOnePropertyTests(unittest.TestCase):
    def test_kmp_and_overlapping_matches_against_slice_search(self):
        original = load('find-the-index-of-the-first-occurrence-in-a-string')
        extended = load('find-the-index-of-the-first-occurrence-in-a-string', 0)
        solver = original['Solution']()
        for text in strings('ab', 7):
            for pattern in strings('ab', 4):
                self.assertEqual(solver.strStr(text, pattern), text.find(pattern), (text, pattern))
                reference = [start for start in range(len(text) - len(pattern) + 1)
                             if text[start:start + len(pattern)] == pattern]
                self.assertEqual(extended['all_occurrences'](text, pattern), reference)

    def test_word_aligned_windows_against_multiset_enumeration(self):
        solver = load('substring-with-concatenation-of-all-words')['Solution']()
        for width in (1, 2):
            vocabulary = list(strings('ab', width))
            vocabulary = [word for word in vocabulary if len(word) == width]
            for word_count in range(1, 4):
                for words in product(vocabulary, repeat=word_count):
                    required = Counter(words)
                    span = width * word_count
                    for text in strings('ab', 7):
                        reference = []
                        for start in range(len(text) - span + 1):
                            counts = Counter(text[index:index + width]
                                             for index in range(start, start + span, width))
                            if counts == required:
                                reference.append(start)
                        self.assertEqual(sorted(solver.findSubstring(text, list(words))),
                                         reference, (text, words))

    def test_minimum_cover_against_all_substrings(self):
        solver = load('minimum-window-substring')['Solution']()
        for text in strings('ab', 7):
            for target in strings('ab', 3):
                required = Counter(target)
                answer = ''
                if target:
                    for start in range(len(text)):
                        for end in range(start + 1, len(text) + 1):
                            candidate = text[start:end]
                            if all(Counter(candidate)[char] >= count
                                   for char, count in required.items()):
                                if not answer or len(candidate) < len(answer):
                                    answer = candidate
                                break
                self.assertEqual(solver.minWindow(text, target), answer, (text, target))

    def test_signed_shortest_subarrays_against_all_ranges(self):
        solver = load('minimum-size-subarray-sum', 0)['shortest_signed_subarray']
        for length in range(6):
            for values in product(range(-2, 3), repeat=length):
                for target in range(1, 5):
                    candidates = [end-start for start in range(length)
                                  for end in range(start + 1, length + 1)
                                  if sum(values[start:end]) >= target]
                    reference = min(candidates, default=0)
                    self.assertEqual(solver(list(values), target), reference, (values, target))

    def test_positive_threshold_counts_against_all_ranges(self):
        solver = load('minimum-size-subarray-sum', 1)['count_threshold_subarrays']
        for length in range(7):
            for values in product(range(1, 4), repeat=length):
                for target in range(1, 9):
                    reference = sum(sum(values[start:end]) >= target
                                    for start in range(length)
                                    for end in range(start + 1, length + 1))
                    self.assertEqual(solver(list(values), target), reference, (values, target))

    def test_frequency_bounded_windows_against_all_ranges(self):
        solver = load('longest-substring-without-repeating-characters', 1)['longest_frequency_bounded']
        for text in strings('ab', 7):
            for limit in range(4):
                reference = max((end-start for start in range(len(text)+1)
                                 for end in range(start, len(text)+1)
                                 if all(count <= limit for count in Counter(text[start:end]).values())), default=0)
                self.assertEqual(solver(text, limit), reference, (text, limit))

    def test_shortest_path_counts_against_independent_dp(self):
        solver = load('jump-game-ii', 1)['count_shortest_jump_paths']
        original = load('jump-game-ii')['Solution']()
        for length in range(1, 7):
            for values in product(range(4), repeat=length):
                distance = [float('inf')] * length
                ways = [0] * length
                distance[0], ways[0] = 0, 1
                for destination in range(1, length):
                    for source in range(destination):
                        if source + values[source] < destination:
                            continue
                        proposed = distance[source] + 1
                        if proposed < distance[destination]:
                            distance[destination] = proposed
                            ways[destination] = ways[source]
                        elif proposed == distance[destination]:
                            ways[destination] += ways[source]
                expected = (-1, 0) if ways[-1] == 0 else (int(distance[-1]), ways[-1])
                self.assertEqual(solver(list(values)), expected, values)
                self.assertEqual(original.jump(list(values)), expected[0], values)

    def test_randomized_collection_representation_under_updates(self):
        namespace = load('insert-delete-getrandom-o1', 0)
        collection = namespace['RandomizedCollection']()
        reference = Counter()
        generator = random.Random(380)
        for _ in range(2000):
            value = generator.randrange(-4, 5)
            if generator.randrange(2):
                absent = reference[value] == 0
                self.assertEqual(collection.insert(value), absent)
                reference[value] += 1
            else:
                present = reference[value] > 0
                self.assertEqual(collection.remove(value), present)
                if present:
                    reference[value] -= 1
                    if reference[value] == 0:
                        del reference[value]
            self.assertEqual(Counter(collection._values), reference)
            indices = {value: {index for index, item in enumerate(collection._values) if item == value}
                       for value in reference}
            self.assertEqual(collection._positions, indices)
            if reference:
                self.assertIn(collection.getRandom(), reference)

    def test_nearby_bucket_search_against_every_pair(self):
        solver = load('contains-duplicate-ii', 1)['nearby_almost_duplicate']
        original = load('contains-duplicate-ii')['Solution']()
        for length in range(6):
            for values in product(range(-2, 3), repeat=length):
                for index_limit in range(4):
                    self.assertEqual(original.containsNearbyDuplicate(list(values), index_limit),
                                     any(values[left] == values[right]
                                         for left in range(length) for right in range(left+1, length)
                                         if right-left <= index_limit))
                    for value_limit in range(3):
                        reference = any(abs(values[left]-values[right]) <= value_limit
                                        for left in range(length) for right in range(left+1, length)
                                        if right-left <= index_limit)
                        self.assertEqual(solver(list(values), index_limit, value_limit), reference,
                                         (values, index_limit, value_limit))

    def test_matrix_updates_against_frozen_original(self):
        life = load('game-of-life')['Solution']()
        zeroes = load('set-matrix-zeroes')['Solution']()
        for rows, columns in ((1, 1), (1, 4), (4, 1), (2, 3), (3, 3)):
            for bits in product(range(2), repeat=rows*columns):
                board = [list(bits[row*columns:(row+1)*columns]) for row in range(rows)]
                result = [row.copy() for row in board]
                life.gameOfLife(result)
                reference = [[0]*columns for _ in range(rows)]
                for row in range(rows):
                    for column in range(columns):
                        neighbors = sum(board[nr][nc]
                                        for nr in range(max(0,row-1), min(rows,row+2))
                                        for nc in range(max(0,column-1), min(columns,column+2))
                                        if (nr,nc) != (row,column))
                        reference[row][column] = int(neighbors == 3 or (neighbors == 2 and board[row][column]))
                self.assertEqual(result, reference)
                result = [row.copy() for row in board]
                zeroes.setZeroes(result)
                reference = [[0 if 0 in board[row] or any(board[nr][column] == 0 for nr in range(rows))
                              else board[row][column] for column in range(columns)] for row in range(rows)]
                self.assertEqual(result, reference)

    def test_signed_rotation_and_ring_roundtrip(self):
        rotate = load('rotate-array')['Solution']()
        rings = load('rotate-image', 1)['rotate_rings']
        for length in range(1, 12):
            values = list(range(length))
            for shift in range(-15, 16):
                result = values.copy()
                rotate.rotate(result, shift)
                offset = shift % length
                self.assertEqual(result, values[-offset:]+values[:-offset] if offset else values)
        for rows in range(1, 6):
            for columns in range(1, 6):
                original = [[row*columns+column for column in range(columns)] for row in range(rows)]
                for shift in range(-8, 9):
                    board = [row.copy() for row in original]
                    rings(board, shift)
                    self.assertEqual(sorted(value for row in board for value in row), list(range(rows*columns)))
                    rings(board, -shift)
                    self.assertEqual(board, original)

    def test_roman_encoding_roundtrip_for_entire_original_domain(self):
        encoder = load('integer-to-roman')['Solution']()
        decoder = load('roman-to-integer', 0)['parse_canonical_roman']
        for value in range(1, 4000):
            self.assertEqual(decoder(encoder.intToRoman(value)), value)

    def test_fixed_buffer_word_reversal_against_token_reference(self):
        solver = load('reverse-words-in-a-string', 0)['reverse_words_buffer']
        for text in strings(' ab', 7):
            buffer = list(text)
            length = solver(buffer)
            self.assertEqual(len(buffer), len(text))
            self.assertEqual(''.join(buffer[:length]), ' '.join(reversed(text.split())))

if __name__ == '__main__':
    unittest.main()
