from src import Client, Schedule
from src.domain import DayOfWeek


def test_client_initialisation():
    suv = Client("suv")

    assert suv.name == "suv" and len(suv.meu_acceso_a_lista) == 0

def test_add_schedule():
    suv = Client("suv")
    suv.add_Schedule(Schedule(DayOfWeek.TUESDAY, 8))

    assert len(suv.meu_acceso_a_lista) == 1

def test_garbage():
    suv = Client("suv")
    suv.add_Schedule(Schedule(DayOfWeek.TUESDAY, 8))
    suv.add_Schedule(129)

    #suv.schedule.clear()
    temp = suv.meu_acceso_a_lista
    temp.append(123)
    assert len(temp) == 3

    assert len(suv.meu_acceso_a_lista) == 2