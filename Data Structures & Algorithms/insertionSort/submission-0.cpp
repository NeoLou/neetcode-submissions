// Definition for a Pair
// class Pair {
// public:
//     int key;
//     string value;
//
//     Pair(int key, string value) : key(key), value(value) {}
// };
class Solution {
public:
    vector<vector<Pair>> insertionSort(vector<Pair>& pairs) {
        vector<vector<Pair>> res;
        vector<Pair> state;
        for (int i = 0; i < pairs.size(); i++) {
            int swap_ind = i;
            while (swap_ind > 0) {
                if (pairs[swap_ind - 1].key > pairs[swap_ind].key) {
                    swap(pairs[swap_ind - 1], pairs[swap_ind]);
                    swap_ind--;
                }
                else
                    break;
            }
            state = pairs;
            res.push_back(state);
        }
        return res;
    }
};
