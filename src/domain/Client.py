from .Schedule import Schedule


class Client:
    def __init__(self, name: str):
        self.name = name
        self.schedule: list[Schedule] = []

    def add_Schedule(self):
        pass