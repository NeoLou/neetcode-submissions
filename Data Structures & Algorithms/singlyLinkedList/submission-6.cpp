class LinkedList {
private:
    struct Node {
        int value;
        Node* next;
    };
    Node* head = nullptr;
    Node* tail = nullptr;
    int size = 0;

public:
    LinkedList() {}

    int get(int index) {
        if (index >= size)
            return -1;
        Node* cur = head;
        for (int i = 0; i < index; i++)
            cur = cur->next;
        return cur->value;
    }

    void insertHead(int val) {
        Node* new_head = new Node;
        new_head->value = val;
        new_head->next = head;
        head = new_head;
        if (tail == nullptr)
            tail = head;
        size++;
    }
    
    void insertTail(int val) {
        Node* new_tail = new Node;
        new_tail->value = val;
        new_tail->next = nullptr;
        if (tail == nullptr) {
            head = new_tail;
        }
        else {
            tail->next = new_tail; 
        }
        tail = new_tail;
        size++;
    }

    bool remove(int index) {
        if (index >= size)
            return false;
        if (size == 1) {
            delete head;
            head = nullptr;
            tail = nullptr;
            size--;
            return true;
        }
        Node* cur = head;
        Node* prev;
        for (int i = 0; i < index; i++) {
            prev = cur;
            cur = cur->next;
        }
        if (cur == head) 
            head = cur->next;
        else {
            prev->next = cur->next;
            if (cur == tail)
                tail = prev;
        }
        delete cur;
        size--;
        return true;
    }

    vector<int> getValues() {
        vector<int> res(size);
        Node* cur = head;
        for (int i = 0; i < size; i++) {
            res[i] = cur->value;
            cur = cur->next;
        }
        return res;
    }
};
