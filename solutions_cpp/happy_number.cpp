
// Repeated digit-square sums eventually enter a cycle; success is the fixed point 1.
class Solution {
    static int square_digit_sum(int value) {
        int total = 0;
        while (value) {
            int digit = value % 10;
            value /= 10;
            total += digit * digit;
        }
        return total;
    }

  public:
    bool isHappy(int n) {
        int slow = n, fast = square_digit_sum(n);
        while (slow != fast) {
            slow = square_digit_sum(slow);
            fast = square_digit_sum(square_digit_sum(fast));
        }
        return slow == 1;
    }
};
