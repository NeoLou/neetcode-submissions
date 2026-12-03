class Solution {
public:
    int rec_search(int l, int r, vector<int>& nums, int target) {
        if (l > r) return -1;
        int m = l + (r - l) / 2;

        if (nums[m] == target) return m;
        if (nums[m] < target) return rec_search(m+1, r, nums, target);
        else return rec_search(l, m - 1, nums, target);
    }
    int search(vector<int>& nums, int target) {
        return rec_search(0, nums.size() - 1, nums, target);
    }
};
