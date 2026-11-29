"""Deterministic contract tests for study-plan entries 101–150."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = {'letter-combinations-of-a-phone-number': {'main': ['assert Solution().letterCombinations("") == []', 'assert Solution().letterCombinations("2") == ["a", "b", "c"]', 'assert len(Solution().letterCombinations("79")) == 16 and len(set(Solution().letterCombinations("23"))) == 9'], 'variations': ['assert count_keypad("79") == 16 and count_keypad("") == 0', 'assert matching_words("23", ["ad", "be", "cat"]) == ["ad", "be"]']}, 'combinations': {'main': ['assert Solution().combine(4, 2) == [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]', 'assert Solution().combine(1,1) == [[1]]', 'assert Solution().combine(3,3) == [[1,2,3]]'], 'variations': ['assert count_combinations(5, 2) == 10 and count_combinations(4, 0) == 1', 'assert combinations_with_replacement(2, 2) == [[1,1],[1,2],[2,2]]']}, 'permutations': {'main': ['assert Solution().permute([7]) == [[7]]', 'assert sorted(Solution().permute([0,1])) == [[0,1],[1,0]]', 'values=[1,2,3]; result=Solution().permute(values); assert len(result)==6 and values==[1,2,3] and len({tuple(p) for p in result})==6'], 'variations': ['assert sorted(unique_permutations([1,1,2])) == [[1,1,2],[1,2,1],[2,1,1]]', 'values=[1,3,2]; next_permutation(values); assert values == [2,1,3]']}, 'combination-sum': {'main': ['assert Solution().combinationSum([2,3,6,7],7) == [[2,2,3],[7]]', 'assert Solution().combinationSum([2],1) == []', 'assert Solution().combinationSum([3],9) == [[3,3,3]]'], 'variations': ['assert bounded_combinations([1,1,2], 2) == [[1,1],[2]]', 'assert count_sums([1,2], 4) == 3']}, 'n-queens-ii': {'main': ['assert Solution().totalNQueens(1) == 1', 'assert Solution().totalNQueens(4) == 2', 'assert Solution().totalNQueens(2) == 0 and Solution().totalNQueens(8) == 92'], 'variations': ['assert queens_boards(1) == [["Q"]] and len(queens_boards(4)) == 2', 'assert count_blocked_queens(4, {(0,1)}) == 1']}, 'generate-parentheses': {'main': ['assert Solution().generateParenthesis(1) == ["()"]', 'assert set(Solution().generateParenthesis(2)) == {"(())", "()()"}', 'assert len(Solution().generateParenthesis(3)) == 5'], 'variations': ['assert bounded_parentheses(3, 1) == ["()()()"]', 'assert count_parentheses(3) == 5 and count_parentheses(0) == 1']}, 'word-search': {'main': ['assert Solution().exist([["A"]], "A")', 'assert not Solution().exist([["A","B"]], "ABA")', 'board=[["A","B"],["C","D"]]; assert Solution().exist(board,"ABD") and board==[["A","B"],["C","D"]]'], 'variations': ['assert word_path([["A","B"],["C","D"]], "ABD") == [(0,0),(0,1),(1,1)]', 'assert reusable_word([["A","B"]], "ABA")']}, 'convert-sorted-array-to-binary-search-tree': {'main': ['assert Solution().sortedArrayToBST([]) is None', 'root=Solution().sortedArrayToBST([1]); assert root.val==1 and root.left is None and root.right is None', '\nroot=Solution().sortedArrayToBST(list(range(100)))\ndef check(node):\n    if node is None: return [],0\n    left,lh=check(node.left); right,rh=check(node.right)\n    assert abs(lh-rh)<=1\n    return left+[node.val]+right,1+max(lh,rh)\nassert check(root)[0]==list(range(100))\n'], 'variations': ['root=sorted_list_tree(ListNode(1,ListNode(2,ListNode(3)))); assert (root.val,root.left.val,root.right.val)==(2,1,3)', 'root=unsorted_keys_tree([3,1,2]); assert root.val==2 and root.left.val==1 and root.right.val==3']}, 'sort-list': {'main': ['assert Solution().sortList(None) is None', 'node=ListNode(5); assert Solution().sortList(node) is node', 'root=Solution().sortList(ListNode(4,ListNode(2,ListNode(1,ListNode(3))))); values=[]\nwhile root: values.append(root.val); root=root.next\nassert values==[1,2,3,4]'], 'variations': ['head=ListNode(3,ListNode(1)); result=sorted_copy(head); assert result.val==1 and result.next.val==3 and head.val==3 and head.next.val==1 and result is not head', 'root=sort_three_values(ListNode(2,ListNode(0,ListNode(1)))); assert (root.val,root.next.val,root.next.next.val)==(0,1,2)']}, 'construct-quad-tree': {'main': ['root=Solution().construct([[1]]); assert root.isLeaf and root.val', 'root=Solution().construct([[0,0],[0,0]]); assert root.isLeaf and not root.val', 'root=Solution().construct([[1,0],[0,1]]); assert not root.isLeaf and root.topLeft.val and not root.topRight.val and not root.bottomLeft.val and root.bottomRight.val'], 'variations': ['assert decode_quad(Node(True,True),2)==[[1,1],[1,1]]', 'assert count_quad_ones(Solution().construct([[1,0],[0,1]]),2)==2']}, 'merge-k-sorted-lists': {'main': ['assert Solution().mergeKLists([]) is None', 'assert Solution().mergeKLists([None,None]) is None', 'head=Solution().mergeKLists([ListNode(1,ListNode(4)),ListNode(1,ListNode(3)),ListNode(2)]); values=[]\nwhile head: values.append(head.val); head=head.next\nassert values==[1,1,2,3,4]'], 'variations': ['assert merge_arrays([[1,3],[],[2,2]])==[1,2,2,3]', 'head=merge_unique([ListNode(1,ListNode(1)),ListNode(1,ListNode(2))]); assert head.val==1 and head.next.val==2 and head.next.next is None']}, 'maximum-subarray': {'main': ['assert Solution().maxSubArray([-3,-1,-2])==-1', 'assert Solution().maxSubArray([5])==5', 'assert Solution().maxSubArray([-2,1,-3,4,-1,2,1,-5,4])==6'], 'variations': ['assert max_subarray_range([-2,3,4,-8])==(7,1,3)', 'assert max_subarray_one_deletion([1,-2,0,3])==4 and max_subarray_one_deletion([-2])==-2']}, 'maximum-sum-circular-subarray': {'main': ['assert Solution().maxSubarraySumCircular([5,-3,5])==10', 'assert Solution().maxSubarraySumCircular([-3,-2,-3])==-2', 'assert Solution().maxSubarraySumCircular([7])==7'], 'variations': ['assert minimum_circular([-5,3,-5])==-10', 'assert fixed_circular_sum([5,-3,5],2)==10']}, 'search-insert-position': {'main': ['assert Solution().searchInsert([1,3,5,6],5)==2', 'assert Solution().searchInsert([1,3,5,6],2)==1', 'assert Solution().searchInsert([1],2)==1 and Solution().searchInsert([1],0)==0'], 'variations': ['assert upper_bound([1,2,2,4],2)==3', 'assert nearest_value([1,3,7],5)==3']}, 'search-a-2d-matrix': {'main': ['assert Solution().searchMatrix([[1,3,5],[7,9,11]],9)', 'assert not Solution().searchMatrix([[1,3,5],[7,9,11]],6)', 'assert Solution().searchMatrix([[1]],1) and not Solution().searchMatrix([],1)'], 'variations': ['assert search_row_column_sorted([[1,4],[2,5]],2)', 'assert count_matrix_less([[1,2],[2,5]],3)==3']}, 'find-peak-element': {'main': ['assert Solution().findPeakElement([1])==0', 'assert Solution().findPeakElement([1,2,3,1])==2', 'nums=[1,2,1,3,5,6,4]; i=Solution().findPeakElement(nums); assert (i==0 or nums[i]>nums[i-1]) and (i==len(nums)-1 or nums[i]>nums[i+1])'], 'variations': ['assert all_peaks([1,3,2,4,1])==[1,3]', 'r,c=matrix_peak([[1,4],[3,2]]); assert (r,c) in {(0,1),(1,0)}']}, 'search-in-rotated-sorted-array': {'main': ['assert Solution().search([4,5,6,7,0,1,2],0)==4', 'assert Solution().search([4,5,6,7,0,1,2],3)==-1', 'assert Solution().search([1],1)==0 and Solution().search([1],0)==-1'], 'variations': ['assert rotated_contains([1,0,1,1,1],0) and not rotated_contains([1,1,1],2)', 'assert rotation_index([4,5,1,2,3])==2 and rotation_index([1,2,3])==0']}, 'find-first-and-last-position-of-element-in-sorted-array': {'main': ['assert Solution().searchRange([5,7,7,8,8,10],8)==[3,4]', 'assert Solution().searchRange([],0)==[-1,-1]', 'assert Solution().searchRange([2,2,2],2)==[0,2] and Solution().searchRange([2],3)==[-1,-1]'], 'variations': ['assert count_occurrences([1,2,2,2,4],2)==3', 'assert descending_range([9,7,7,3],7)==[1,2]']}, 'find-minimum-in-rotated-sorted-array': {'main': ['assert Solution().findMin([3,4,5,1,2])==1', 'assert Solution().findMin([1,2,3])==1', 'assert Solution().findMin([2,1])==1 and Solution().findMin([8])==8'], 'variations': ['assert rotated_min_duplicates([2,2,2,0,1])==0 and rotated_min_duplicates([1,1])==1', 'assert rotated_maximum([3,4,1,2])==4 and rotated_maximum([1])==1']}, 'median-of-two-sorted-arrays': {'main': ['assert Solution().findMedianSortedArrays([1,3],[2])==2.0', 'assert Solution().findMedianSortedArrays([1,2],[3,4])==2.5', 'assert Solution().findMedianSortedArrays([],[1])==1.0'], 'variations': ['assert kth_two_sorted([1,4],[2,3,5],4)==4', 'assert median_many([[1,5],[2,4],[3]])==3.0 and median_many([[1],[2]])==1.5']}, 'kth-largest-element-in-an-array': {'main': ['assert Solution().findKthLargest([3,2,1,5,6,4],2)==5', 'assert Solution().findKthLargest([3,2,3,1,2,4,5,5,6],4)==4', 'assert Solution().findKthLargest([-1],1)==-1'], 'variations': ['assert kth_distinct([5,5,4,3],2)==4', 'assert stream_kth([3,1,5],2)==[None,1,3]']}, 'ipo': {'main': ['assert Solution().findMaximizedCapital(2,0,[1,2,3],[0,1,1])==4', 'assert Solution().findMaximizedCapital(1,0,[5],[1])==0', 'assert Solution().findMaximizedCapital(0,7,[2],[0])==7'], 'variations': ['assert select_projects(2,0,[1,2,3],[0,1,1])==(4,[0,2])', 'assert projects_to_goal(0,4,[1,3],[0,1])==2 and projects_to_goal(0,1,[2],[1])==-1']}, 'find-k-pairs-with-smallest-sums': {'main': ['assert Solution().kSmallestPairs([1,7,11],[2,4,6],3)==[[1,2],[1,4],[1,6]]', 'assert Solution().kSmallestPairs([], [1],3)==[]', 'assert Solution().kSmallestPairs([1,1],[1],5)==[[1,1],[1,1]]'], 'variations': ['result=largest_pairs([1,3],[2,4],2); assert [sum(pair) for pair in result]==[7,5]', 'assert count_pairs_at_most([1,3],[2,4],5)==3']}, 'find-median-from-data-stream': {'main': ['finder=MedianFinder(); finder.addNum(1); assert finder.findMedian()==1.0', 'finder=MedianFinder(); finder.addNum(1); finder.addNum(2); assert finder.findMedian()==1.5; finder.addNum(3); assert finder.findMedian()==2.0', 'finder=MedianFinder(); [finder.addNum(x) for x in [-5,-1,-3,-3]]; assert finder.findMedian()==-3.0'], 'variations': ['stream=BoundedMedian(); [stream.add(x) for x in [1,100,2]]; assert stream.median()==2.0', 'assert prefix_medians([2,1,3])==[2.0,1.5,2.0]']}, 'add-binary': {'main': ['assert Solution().addBinary("11","1")=="100"', 'assert Solution().addBinary("0","0")=="0"', 'assert Solution().addBinary("1010","1011")=="10101"'], 'variations': ['assert add_in_base("77","1",8)=="100"', 'assert sum_binary(["1","10","11"])=="110" and sum_binary([])=="0"']}, 'reverse-bits': {'main': ['assert Solution().reverseBits(0)==0', 'assert Solution().reverseBits(1)==1<<31', 'assert Solution().reverseBits(43261596)==964176192 and Solution().reverseBits(0xffffffff)==0xffffffff'], 'variations': ['assert reverse_width(3,4)==12 and reverse_width(0,0)==0', 'assert reverse_bytes32(0x12345678)==0x78563412']}, 'number-of-1-bits': {'main': ['assert Solution().hammingWeight(0)==0', 'assert Solution().hammingWeight(11)==3', 'assert Solution().hammingWeight(0xffffffff)==32'], 'variations': ['assert hamming_distance(1,4)==2', 'assert bit_counts(5)==[0,1,1,2,1,2]']}, 'single-number': {'main': ['assert Solution().singleNumber([2,2,1])==1', 'assert Solution().singleNumber([4,1,2,1,2])==4', 'assert Solution().singleNumber([-7])==-7'], 'variations': ['assert set(two_singletons([1,2,1,3,2,5]))=={3,5}', 'assert missing_number([3,0,1])==2 and missing_number([])==0']}, 'single-number-ii': {'main': ['assert Solution().singleNumber([2,2,3,2])==3', 'assert Solution().singleNumber([0,1,0,1,0,1,99])==99', 'assert Solution().singleNumber([-2,-2,-2,-3])==-3 and Solution().singleNumber([-2147483648])==-2147483648'], 'variations': ['assert singleton_mod_k([6,6,6,6,-2],4)==-2', 'assert doubleton_among_triples([5,5,5,-7,-7])==-7']}, 'bitwise-and-of-numbers-range': {'main': ['assert Solution().rangeBitwiseAnd(5,7)==4', 'assert Solution().rangeBitwiseAnd(0,0)==0', 'assert Solution().rangeBitwiseAnd(1,2147483647)==0 and Solution().rangeBitwiseAnd(12,12)==12'], 'variations': ['assert range_or(5,7)==7 and range_or(8,8)==8', 'assert range_xor(5,7)==4 and range_xor(0,0)==0']}, 'palindrome-number': {'main': ['assert Solution().isPalindrome(121)', 'assert not Solution().isPalindrome(-121) and not Solution().isPalindrome(10)', 'assert Solution().isPalindrome(0) and Solution().isPalindrome(1221)'], 'variations': ['assert palindrome_in_base(9,2) and not palindrome_in_base(10,2)', 'assert next_palindrome(123)==131 and next_palindrome(999)==1001 and next_palindrome(0)==1']}, 'plus-one': {'main': ['assert Solution().plusOne([1,2,3])==[1,2,4]', 'assert Solution().plusOne([9,9])==[1,0,0]', 'assert Solution().plusOne([0])==[1]'], 'variations': ['assert add_to_digits([9,9],23)==[1,2,2]', 'assert increment_base([1,1],2)==[1,0,0]']}, 'factorial-trailing-zeroes': {'main': ['assert Solution().trailingZeroes(3)==0', 'assert Solution().trailingZeroes(25)==6', 'assert Solution().trailingZeroes(0)==0 and Solution().trailingZeroes(125)==31'], 'variations': ['assert factorial_zeroes_base(5,12)==1 and factorial_zeroes_base(10,2)==8', 'assert first_factorial_with_zeroes(6)==25 and first_factorial_with_zeroes(0)==0']}, 'sqrtx': {'main': ['assert Solution().mySqrt(4)==2', 'assert Solution().mySqrt(8)==2', 'assert Solution().mySqrt(0)==0 and Solution().mySqrt(2147483647)==46340'], 'variations': ['assert is_perfect_square(16) and not is_perfect_square(15)', 'assert integer_kth_root(28,3)==3 and integer_kth_root(0,5)==0']}, 'powx-n': {'main': ['assert Solution().myPow(2.0,10)==1024.0', 'assert Solution().myPow(2.0,-2)==0.25', 'assert Solution().myPow(5.0,0)==1.0 and abs(Solution().myPow(2.1,3)-9.261)<1e-12'], 'variations': ['assert modular_power(2,10,1000)==24 and modular_power(7,0,1)==0', 'assert geometric_sum_mod(2,4,100)==15 and geometric_sum_mod(3,0,7)==0']}, 'max-points-on-a-line': {'main': ['assert Solution().maxPoints([[1,1],[2,2],[3,3]])==3', 'assert Solution().maxPoints([[0,0],[0,1],[0,-1],[1,2]])==3', 'assert Solution().maxPoints([[2,7]])==1'], 'variations': ['assert max_points_duplicates([[0,0],[0,0],[1,1]])==3', 'assert not all_collinear([[0,0],[1,1],[2,3]]) and all_collinear([[1,1],[1,1],[2,2]])']}, 'climbing-stairs': {'main': ['assert Solution().climbStairs(1)==1', 'assert Solution().climbStairs(2)==2', 'assert Solution().climbStairs(5)==8 and Solution().climbStairs(45)==1836311903'], 'variations': ['assert stairs_three(3)==4 and stairs_three(0)==1', 'assert stairs_with_blocks(3,{2})==1 and stairs_with_blocks(2,{1,2})==0']}, 'house-robber': {'main': ['assert Solution().rob([1,2,3,1])==4', 'assert Solution().rob([2,7,9,3,1])==12', 'assert Solution().rob([0])==0 and Solution().rob([5])==5'], 'variations': ['assert rob_circle([2,3,2])==3 and rob_circle([1])==1', 'assert rob_with_indices([2,7,9,3,1])==(12,[0,2,4])']}, 'word-break': {'main': ['assert Solution().wordBreak("leetcode",["leet","code"])', 'assert Solution().wordBreak("applepenapple",["apple","pen"])', 'assert not Solution().wordBreak("catsandog",["cats","dog","sand","and","cat"])'], 'variations': ['assert segment_words("leetcode",["leet","code"])==["leet","code"] and segment_words("a",["b"]) is None', 'assert count_segmentations("aaaa",["a","aa"])==5']}, 'coin-change': {'main': ['assert Solution().coinChange([1,2,5],11)==3', 'assert Solution().coinChange([2],3)==-1', 'assert Solution().coinChange([1],0)==0 and Solution().coinChange([1,3,4],6)==2'], 'variations': ['assert minimum_coins([1,3,4],6)==[3,3] and minimum_coins([2],3) is None', 'assert coin_combinations([1,2,5],5)==4']}, 'longest-increasing-subsequence': {'main': ['assert Solution().lengthOfLIS([10,9,2,5,3,7,101,18])==4', 'assert Solution().lengthOfLIS([7,7,7])==1', 'assert Solution().lengthOfLIS([1])==1 and Solution().lengthOfLIS([4,3,2,1])==1'], 'variations': ['assert nondecreasing_length([2,2,2])==3', 'assert increasing_subsequence([3,1,2,4])==[1,2,4]']}, 'triangle': {'main': ['assert Solution().minimumTotal([[2],[3,4],[6,5,7],[4,1,8,3]])==11', 'assert Solution().minimumTotal([[-10]])==-10', 'assert Solution().minimumTotal([[1],[-2,3],[-4,5,-6]])==-5'], 'variations': ['assert triangle_path([[1],[2,3],[9,1,8]])==(4,[0,0,1])', 'assert triangle_minimum_count([[1],[2,2]])==(3,2)']}, 'minimum-path-sum': {'main': ['assert Solution().minPathSum([[1,3,1],[1,5,1],[4,2,1]])==7', 'assert Solution().minPathSum([[5]])==5', 'assert Solution().minPathSum([[1,2,3]])==6 and Solution().minPathSum([[1],[2],[3]])==6'], 'variations': ['assert weighted_obstacle_path([[1,None],[2,3]])==6 and weighted_obstacle_path([[None]])==-1', 'assert diagonal_path_sum([[1,100],[100,1]])==2 and diagonal_path_sum([[5,1]])==6 and diagonal_path_sum([[5,1],[9,9]])==14']}, 'unique-paths-ii': {'main': ['assert Solution().uniquePathsWithObstacles([[0,0,0],[0,1,0],[0,0,0]])==2', 'assert Solution().uniquePathsWithObstacles([[1]])==0', 'assert Solution().uniquePathsWithObstacles([[0]])==1 and Solution().uniquePathsWithObstacles([[0,1,0]])==0'], 'variations': ['assert paths_one_removal([[0,1],[1,0]])==2 and paths_one_removal([[1]])==1', 'assert unobstructed_paths(3,7)==28 and unobstructed_paths(1,1)==1']}, 'longest-palindromic-substring': {'main': ['assert Solution().longestPalindrome("babad") in {"bab","aba"}', 'assert Solution().longestPalindrome("cbbd")=="bb"', 'assert Solution().longestPalindrome("a")=="a" and Solution().longestPalindrome("aaaa")=="aaaa"'], 'variations': ['assert count_palindromic_substrings("aaa")==6', 'assert palindromic_subsequence_length("bbbab")==4']}, 'interleaving-string': {'main': ['assert Solution().isInterleave("aabcc","dbbca","aadbbcbcac")', 'assert not Solution().isInterleave("aabcc","dbbca","aadbbbaccc")', 'assert Solution().isInterleave("","","") and Solution().isInterleave("abc","","abc")'], 'variations': ['assert count_interleavings("a","a","aa")==2', 'assert wildcard_interleaving("ab","cd","a?bd")']}, 'edit-distance': {'main': ['assert Solution().minDistance("horse","ros")==3', 'assert Solution().minDistance("intention","execution")==5', 'assert Solution().minDistance("","abc")==3 and Solution().minDistance("same","same")==0'], 'variations': ['assert weighted_edit("a","b",1,1,5)==2', 'assert insertion_deletion_distance("sea","eat")==2 and insertion_deletion_distance("a","b")==2']}, 'best-time-to-buy-and-sell-stock-iii': {'main': ['assert Solution().maxProfit([3,3,5,0,0,3,1,4])==6', 'assert Solution().maxProfit([1,2,3,4,5])==4', 'assert Solution().maxProfit([7,6,4,3,1])==0 and Solution().maxProfit([1])==0'], 'variations': ['assert profit_k_transactions([2,4,1,5],2)==6', 'assert profit_with_cooldown([1,2,3,0,2])==3']}, 'best-time-to-buy-and-sell-stock-iv': {'main': ['assert Solution().maxProfit(2,[3,2,6,5,0,3])==7', 'assert Solution().maxProfit(0,[1,5])==0', 'assert Solution().maxProfit(100,[1,2,1,4])==4 and Solution().maxProfit(1,[5])==0'], 'variations': ['assert profit_with_fee([1,3,2,8,4,9],2)==8', 'assert profit_exactly_k([5,4,3,2],2)==-2 and profit_exactly_k([1],1) is None']}, 'maximal-square': {'main': ['assert Solution().maximalSquare([["1","1"],["1","1"]])==4', 'assert Solution().maximalSquare([["0"]])==0', 'assert Solution().maximalSquare([["1"]])==1 and Solution().maximalSquare([["1","0"],["1","1"]])==1'], 'variations': ['assert count_one_squares([[1,1],[1,1]])==5', 'assert maximal_rectangle([["1","1","1"],["1","1","1"]])==6']}}

def load(slug):
    name = "batch3_" + slug.replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, ROOT / "solutions" / (slug.replace("-", "_") + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

class BatchThreeTests(unittest.TestCase):
    def test_original_contracts(self):
        for slug, cases in CASES.items():
            for index, statement in enumerate(cases["main"]):
                with self.subTest(slug=slug, case=index):
                    namespace = vars(load(slug)).copy()
                    exec(statement, namespace)

    def test_solved_variations(self):
        for slug, cases in CASES.items():
            guide = json.loads((ROOT / "data/guides" / (slug + ".json")).read_text())
            for index, (variation, statement) in enumerate(zip(guide["variations"], cases["variations"])):
                with self.subTest(slug=slug, variation=index):
                    namespace = vars(load(slug)).copy()
                    exec(variation["code"], namespace)
                    exec(statement, namespace)


class BatchThreeDifferentialTests(unittest.TestCase):
    """Compare optimized implementations against small exhaustive references."""

    def test_enumeration_and_linked_lists(self):
        import itertools
        import random
        rng = random.Random(3101)
        for n in range(1, 7):
            for k in range(n + 1):
                actual = load('combinations').Solution().combine(n, k)
                self.assertEqual(actual, [list(x) for x in itertools.combinations(range(1, n + 1), k)])
            actual = load('permutations').Solution().permute(list(range(n)))
            self.assertEqual({tuple(x) for x in actual}, set(itertools.permutations(range(n))))
        for _ in range(80):
            values = [rng.randrange(-8, 9) for _ in range(rng.randrange(20))]
            module = load('sort-list')
            dummy = module.ListNode()
            tail = dummy
            original_ids = set()
            for value in values:
                tail.next = module.ListNode(value)
                tail = tail.next
                original_ids.add(id(tail))
            head = module.Solution().sortList(dummy.next)
            observed = []
            observed_ids = set()
            while head:
                self.assertNotIn(id(head), observed_ids, 'output must not contain a cycle')
                observed_ids.add(id(head))
                observed.append(head.val)
                head = head.next
            self.assertEqual(observed, sorted(values))
            self.assertEqual(observed_ids, original_ids, 'sorting must preserve node identities')

    def test_kadane_and_search_boundaries(self):
        import bisect
        import random
        rng = random.Random(3102)
        for _ in range(150):
            values = [rng.randrange(-6, 7) for _ in range(rng.randrange(1, 14))]
            ordinary = max(sum(values[start:stop]) for start in range(len(values)) for stop in range(start + 1, len(values) + 1))
            circular = max(sum(values[(start + offset) % len(values)] for offset in range(length))
                           for start in range(len(values)) for length in range(1, len(values) + 1))
            self.assertEqual(load('maximum-subarray').Solution().maxSubArray(values), ordinary)
            self.assertEqual(load('maximum-sum-circular-subarray').Solution().maxSubarraySumCircular(values), circular)
            ordered = sorted(values)
            target = rng.randrange(-9, 10)
            self.assertEqual(load('search-insert-position').Solution().searchInsert(ordered, target), bisect.bisect_left(ordered, target))
            positions = [i for i, value in enumerate(ordered) if value == target]
            expected = [positions[0], positions[-1]] if positions else [-1, -1]
            self.assertEqual(load('find-first-and-last-position-of-element-in-sorted-array').Solution().searchRange(ordered, target), expected)
            distinct = sorted(set(values))
            shift = rng.randrange(len(distinct))
            rotated = distinct[shift:] + distinct[:shift]
            expected = rotated.index(target) if target in rotated else -1
            self.assertEqual(load('search-in-rotated-sorted-array').Solution().search(rotated, target), expected)
            self.assertEqual(load('find-minimum-in-rotated-sorted-array').Solution().findMin(rotated), min(rotated))

    def test_medians_selection_and_pair_frontiers(self):
        import random
        import statistics
        rng = random.Random(3103)
        for _ in range(120):
            first = sorted(rng.randrange(-10, 11) for _ in range(rng.randrange(12)))
            second = sorted(rng.randrange(-10, 11) for _ in range(rng.randrange(1, 12)))
            self.assertEqual(load('median-of-two-sorted-arrays').Solution().findMedianSortedArrays(first, second), statistics.median(first + second))
            values = first + second
            rank = rng.randrange(1, len(values) + 1)
            saved = values.copy()
            self.assertEqual(load('kth-largest-element-in-an-array').Solution().findKthLargest(values, rank), sorted(values)[-rank])
            self.assertEqual(values, saved, 'quickselect must preserve caller input')
            count = rng.randrange(15)
            pairs = load('find-k-pairs-with-smallest-sums').Solution().kSmallestPairs(first, second, count)
            expected_sums = sorted(a + b for a in first for b in second)[:count]
            self.assertEqual([sum(pair) for pair in pairs], expected_sums)
            finder = load('find-median-from-data-stream').MedianFinder()
            for index, value in enumerate(values):
                finder.addNum(value)
                self.assertEqual(finder.findMedian(), statistics.median(values[:index + 1]))

    def test_bit_and_integer_arithmetic(self):
        import functools
        import math
        import operator
        import random
        rng = random.Random(3104)
        for _ in range(200):
            first, second = rng.randrange(1 << 60), rng.randrange(1 << 60)
            self.assertEqual(load('add-binary').Solution().addBinary(bin(first)[2:], bin(second)[2:]), bin(first + second)[2:])
            word = rng.randrange(1 << 32)
            self.assertEqual(load('reverse-bits').Solution().reverseBits(word), int(f'{word:032b}'[::-1], 2))
            self.assertEqual(load('number-of-1-bits').Solution().hammingWeight(word), word.bit_count())
            left = rng.randrange(300)
            right = left + rng.randrange(50)
            expected = functools.reduce(operator.and_, range(left, right + 1))
            self.assertEqual(load('bitwise-and-of-numbers-range').Solution().rangeBitwiseAnd(left, right), expected)
            value = rng.randrange(-1_000_000, 1_000_000)
            self.assertEqual(load('palindrome-number').Solution().isPalindrome(value), str(value) == str(value)[::-1])
            nonnegative = abs(value)
            self.assertEqual(load('sqrtx').Solution().mySqrt(nonnegative), math.isqrt(nonnegative))
            digits = list(map(int, str(nonnegative)))
            self.assertEqual(load('plus-one').Solution().plusOne(digits), list(map(int, str(nonnegative + 1))))
        for n in range(100):
            factorial = str(math.factorial(n))
            zeroes = len(factorial) - len(factorial.rstrip('0'))
            self.assertEqual(load('factorial-trailing-zeroes').Solution().trailingZeroes(n), zeroes)
        for _ in range(100):
            distinct = rng.sample(range(-500, 501), 8)
            singleton = distinct.pop()
            pairs = [value for value in distinct for _ in range(2)] + [singleton]
            triples = [value for value in distinct for _ in range(3)] + [singleton]
            rng.shuffle(pairs)
            rng.shuffle(triples)
            self.assertEqual(load('single-number').Solution().singleNumber(pairs), singleton)
            self.assertEqual(load('single-number-ii').Solution().singleNumber(triples), singleton)

    def test_house_lis_and_triangle_dp(self):
        import itertools
        import random
        rng = random.Random(3105)
        for _ in range(100):
            values = [rng.randrange(10) for _ in range(rng.randrange(1, 10))]
            expected = max(sum(values[i] for i in range(len(values)) if mask >> i & 1)
                           for mask in range(1 << len(values)) if not (mask & (mask << 1)))
            self.assertEqual(load('house-robber').Solution().rob(values), expected)
            best = 0
            for mask in range(1 << len(values)):
                chosen = [values[i] for i in range(len(values)) if mask >> i & 1]
                if all(a < b for a, b in zip(chosen, chosen[1:])):
                    best = max(best, len(chosen))
            self.assertEqual(load('longest-increasing-subsequence').Solution().lengthOfLIS(values), best)
            rows = rng.randrange(1, 7)
            triangle = [[rng.randrange(-6, 7) for _ in range(row + 1)] for row in range(rows)]
            totals = []
            for directions in itertools.product((0, 1), repeat=rows - 1):
                col, total = 0, triangle[0][0]
                for row, direction in enumerate(directions, 1):
                    col += direction
                    total += triangle[row][col]
                totals.append(total)
            self.assertEqual(load('triangle').Solution().minimumTotal(triangle), min(totals))

    def test_grids_and_manacher(self):
        import functools
        import random
        rng = random.Random(3106)
        for _ in range(150):
            rows, cols = rng.randrange(1, 6), rng.randrange(1, 6)
            grid = [[rng.randrange(6) for _ in range(cols)] for _ in range(rows)]
            @functools.lru_cache(None)
            def minimum(row, col):
                if row == rows - 1 and col == cols - 1:
                    return grid[row][col]
                following = []
                if row + 1 < rows:
                    following.append(minimum(row + 1, col))
                if col + 1 < cols:
                    following.append(minimum(row, col + 1))
                return grid[row][col] + min(following)
            self.assertEqual(load('minimum-path-sum').Solution().minPathSum(grid), minimum(0, 0))
            obstacles = [[rng.randrange(2) for _ in range(cols)] for _ in range(rows)]
            @functools.lru_cache(None)
            def paths(row, col):
                if row >= rows or col >= cols or obstacles[row][col]:
                    return 0
                if row == rows - 1 and col == cols - 1:
                    return 1
                return paths(row + 1, col) + paths(row, col + 1)
            self.assertEqual(load('unique-paths-ii').Solution().uniquePathsWithObstacles(obstacles), paths(0, 0))
            binary = [[str(value) for value in row] for row in obstacles]
            expected_area = 0
            for row in range(rows):
                for col in range(cols):
                    for side in range(1, min(rows - row, cols - col) + 1):
                        if all(binary[r][c] == '1' for r in range(row, row + side) for c in range(col, col + side)):
                            expected_area = max(expected_area, side * side)
            self.assertEqual(load('maximal-square').Solution().maximalSquare(binary), expected_area)
            text = ''.join(rng.choice('abc') for _ in range(rng.randrange(1, 30)))
            expected_length = max(len(text[i:j]) for i in range(len(text)) for j in range(i + 1, len(text) + 1) if text[i:j] == text[i:j][::-1])
            palindrome = load('longest-palindromic-substring').Solution().longestPalindrome(text)
            self.assertIn(palindrome, text)
            self.assertEqual(palindrome, palindrome[::-1])
            self.assertEqual(len(palindrome), expected_length)

    def test_diagonal_path_variant_boundaries(self):
        import functools
        import random
        guide = json.loads((ROOT / 'data/guides/minimum-path-sum.json').read_text())
        namespace = vars(load('minimum-path-sum')).copy()
        exec(guide['variations'][1]['code'], namespace)
        rng = random.Random(3110)
        for rows in range(1, 6):
            for cols in range(1, 6):
                for _ in range(12):
                    grid = [[rng.randrange(11) for _ in range(cols)] for _ in range(rows)]
                    @functools.lru_cache(None)
                    def minimum(row, col):
                        if row == rows - 1 and col == cols - 1:
                            return grid[row][col]
                        candidates = [minimum(r, c) for r, c in ((row+1,col),(row,col+1),(row+1,col+1)) if r < rows and c < cols]
                        return grid[row][col] + min(candidates)
                    self.assertEqual(namespace['diagonal_path_sum'](grid), minimum(0, 0))

    def test_string_dp_and_coin_change(self):
        import functools
        import random
        rng = random.Random(3107)
        for _ in range(100):
            source = ''.join(rng.choice('ab') for _ in range(rng.randrange(7)))
            target = ''.join(rng.choice('ab') for _ in range(rng.randrange(7)))
            matrix = [list(range(len(target) + 1))] + [[i] + [0] * len(target) for i in range(1, len(source) + 1)]
            for i, a in enumerate(source, 1):
                for j, b in enumerate(target, 1):
                    matrix[i][j] = min(matrix[i-1][j] + 1, matrix[i][j-1] + 1, matrix[i-1][j-1] + (a != b))
            self.assertEqual(load('edit-distance').Solution().minDistance(source, target), matrix[-1][-1])
            combined = ''.join(rng.choice('ab') for _ in range(len(source) + len(target)))
            @functools.lru_cache(None)
            def interleave(i, j):
                if i + j == len(combined):
                    return True
                return bool((i < len(source) and source[i] == combined[i+j] and interleave(i+1, j)) or
                            (j < len(target) and target[j] == combined[i+j] and interleave(i, j+1)))
            self.assertEqual(load('interleaving-string').Solution().isInterleave(source, target, combined), interleave(0, 0))
            words = ['a', 'ab', 'ba', 'bbb']
            @functools.lru_cache(None)
            def segment(index):
                return index == len(source) or any(source.startswith(word, index) and segment(index + len(word)) for word in words)
            self.assertEqual(load('word-break').Solution().wordBreak(source, words), segment(0))
            coins = rng.sample(range(1, 9), rng.randrange(1, 5))
            amount = rng.randrange(25)
            frontier = {0}
            observed = {0}
            depth = 0
            while amount not in frontier and frontier:
                frontier = {value + coin for value in frontier for coin in coins if value + coin <= amount and value + coin not in observed}
                observed.update(frontier)
                depth += 1
            expected = depth if amount in frontier else -1
            self.assertEqual(load('coin-change').Solution().coinChange(coins, amount), expected)

    def test_transaction_states(self):
        import functools
        import random
        rng = random.Random(3108)
        for _ in range(150):
            prices = [rng.randrange(10) for _ in range(rng.randrange(1, 10))]
            budget = rng.randrange(5)
            @functools.lru_cache(None)
            def profit(day, remaining, holding):
                if day == len(prices):
                    return float('-inf') if holding else 0
                best = profit(day + 1, remaining, holding)
                if holding and remaining:
                    best = max(best, prices[day] + profit(day + 1, remaining - 1, False))
                elif not holding and remaining:
                    best = max(best, -prices[day] + profit(day + 1, remaining, True))
                return best
            self.assertEqual(load('best-time-to-buy-and-sell-stock-iv').Solution().maxProfit(budget, prices), profit(0, budget, False))
            self.assertEqual(load('best-time-to-buy-and-sell-stock-iii').Solution().maxProfit(prices), profit(0, 2, False))

    def test_exact_geometry_and_greedy_projects(self):
        import functools
        import itertools
        import random
        rng = random.Random(3109)
        for _ in range(80):
            points = rng.sample(list(itertools.product(range(-3, 4), repeat=2)), rng.randrange(1, 9))
            expected = min(1, len(points))
            for first in range(len(points)):
                for second in range(first + 1, len(points)):
                    x,y = points[first]
                    dx,dy = points[second][0]-x,points[second][1]-y
                    expected = max(expected, sum((px-x)*dy == (py-y)*dx for px,py in points))
            self.assertEqual(load('max-points-on-a-line').Solution().maxPoints([list(point) for point in points]), expected)
            size = rng.randrange(1, 7)
            requirements = [rng.randrange(5) for _ in range(size)]
            profits = [rng.randrange(5) for _ in range(size)]
            wealth, budget = rng.randrange(4), rng.randrange(5)
            @functools.lru_cache(None)
            def capital(available, used, remaining):
                best = available
                if remaining:
                    for index in range(size):
                        if not used >> index & 1 and requirements[index] <= available:
                            best = max(best, capital(available + profits[index], used | (1 << index), remaining - 1))
                return best
            self.assertEqual(load('ipo').Solution().findMaximizedCapital(budget, wealth, profits, requirements), capital(wealth, 0, budget))

if __name__ == "__main__":
    unittest.main()
