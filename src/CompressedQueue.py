from collections import deque

class CompressedQueue:
    def __init__(self):
        self.q = deque()
        self.total = 0

    def push(self, item, count=1):
        if count <= 0:
            return
        # 末尾が同じ値なら、要素を増やさずカウントだけ足す
        if self.q and self.q[-1][0] == item:
            self.q[-1][1] += count
        else:
            self.q.append([item, count])
        self.total += count

    def pop(self):
        if not self.q:
            raise IndexError("pop from an empty queue")
        item, count = self.q[0]
        if count > 1:
            self.q[0][1] -= 1
        else:
            self.q.popleft()
        self.total -= 1
        return item

    def __len__(self):
        return self.total

