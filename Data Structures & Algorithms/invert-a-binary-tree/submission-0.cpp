/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    void rec_invertTree(TreeNode* root) {
        if (root->left) {
            rec_invertTree(root->left);
        }
        if (root->right) {
            rec_invertTree(root->right);
        }
        auto temp = root->left;
        root->left = root->right;
        root->right = temp;
    }

    TreeNode* invertTree(TreeNode* root) {
        if (!root) return nullptr;
        rec_invertTree(root);
        return root;
    }
};
