from src import Client

def test_create_client():
    suv = Client("suv")

    assert suv is not None

def test_client_name():
    suv = Client("suv")

    assert suv.name == "suv"