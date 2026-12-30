from src import Team

def test_can_create_team():
    suv = Team("suv")

    assert suv is not None

def test_team_name():

    suv = Team("suv")

    assert suv.name == "suv"
