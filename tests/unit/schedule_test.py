from src import DayOfWeek, Schedule

def test_schedule_return_correct_day():
    suv = Schedule(DayOfWeek.TUESDAY, 24)

    assert suv.day.name == "TUESDAY" and suv.number_of_hours == 24

def if_inputting_a_number_returns_the_correct_date():
    suv = Schedule(2, 24)

    assert suv.day.name == "TUESDAY" and suv.number_of_hours == 24