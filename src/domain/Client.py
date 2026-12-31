from .Schedule import Schedule


class Client:
    def __init__(self, name: str):
        self.name = name
        self.__schedule: list[Schedule] = []

    def add_Schedule(self, schedule : Schedule):
        self.__schedule.append(schedule)

    @property
    def meu_acceso_a_lista(self) -> list[Schedule]:
        return self.__schedule.copy()

