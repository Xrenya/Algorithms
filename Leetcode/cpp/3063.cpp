/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* frequenciesOfElements(ListNode* head) {
        if (!head) {
            return head;
        }
        std::unordered_map<int, int> freq;
        ListNode* cur = head;
        while (cur) {
            freq[cur->val] += 1;
            cur = cur->next;
        }
        ListNode tmp = ListNode(0);
        cur = &tmp;
        for (auto [k, v] : freq) {
            ListNode* node = new ListNode(v);
            cur->next = node;
            cur = cur->next;
        }
        return tmp.next;
    }
};
