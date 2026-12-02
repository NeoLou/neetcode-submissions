class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [None] * capacity
        self.size = 0

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        if self.arr[i] is None:
            self.size += 1
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.arr[self.size] = n
        self.size += 1
        print("pushback")

    def popback(self) -> int:
        self.size -= 1
        self.arr.append([None])
        print("size", self.size)
        return self.arr.pop(self.size)

    def resize(self) -> None:
        self.arr.extend([None] * self.capacity)
        self.capacity *= 2

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        print("capacity: ", self.capacity)
        return self.capacity