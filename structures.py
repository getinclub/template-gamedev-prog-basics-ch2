class Queue:
    def __init__(self) -> None:
        self._items: list = []

    def enqueue(self, item) -> None:
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError
