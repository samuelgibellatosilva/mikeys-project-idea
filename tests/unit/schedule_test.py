import pytest
from src import DayOfWeek, Schedule

def test_schedule_return_correct_day_and_hour():
    suv = Schedule(DayOfWeek.TUESDAY, 6)

    assert suv.day.name == "TUESDAY" and suv.number_of_hours == 6

@pytest.mark.parametrize("hours", [0, 9, -8, "abc"])

def test_wrong_parameters_for_number_of_hours_raises_error(hours):

    with pytest.raises((TypeError, ValueError)):
        Schedule(DayOfWeek.TUESDAY, hours)

@pytest.mark.parametrize("day_of_week", [2, "Tuesday"])
def test_wrong_parameters_for_days_of_weeks(day_of_week):

    with pytest.raises(TypeError):
        Schedule(day_of_week, 5)
