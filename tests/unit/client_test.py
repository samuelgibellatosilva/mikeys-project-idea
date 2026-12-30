from src import Client

def test_create_client():
    suv = Client("suv")

    assert suv is not None