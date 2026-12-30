from .DayOfWeek import DayOfWeek

class Schedule:
    def __init__(self, day_of_week: DayOfWeek, number_of_hours: int):
        if not 1 <= number_of_hours <= 8:
            raise ValueError("Invalid number_of_hours, hours my be in between 1 and 8")
        self.day= day_of_week
        self.number_of_hours= number_of_hours

