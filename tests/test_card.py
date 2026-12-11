import pytest 
from fastapi.testclinet import TestClient 
from main import app, cards

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_cards(): 
    cards.clear()
    cards[1] = {
        "card_id": 898, 
        "name": "soldier rabbit", 
        "cost": 0.32, 
        "mana_cost": "1CL2WH", 
        "rarity": "common", 
        "quanity": 10, 
    }
    yield 
    cards.clear()

# TEST GET 
def test_returns_cards(): 
    response = client.get("/cards/1")
    assert response.status_code == 200
    assert response.json() == {
        "card_id": 898, 
        "name": "soldier rabbit", 
        "cost": 0.32, 
        "mana_cost": "1CL2WH", 
        "rarity": "common", 
        "quanity": 10, 
    }

# TEST POST 
def test_creates_card(): 
    response = client.post("/item/2", json={
        "card_id": 899, 
        "name": "guard rabbit", 
        "cost": 0.25, 
        "mana_cost": "3BL", 
        "rarity": "common", 
        "quanity": 4, 
    })
    assert response.status_code == 201
    assert response.json() == {
        "card_id": 899, 
        "name": "guard rabbit", 
        "cost": 0.25, 
        "mana_cost": "3BL", 
        "rarity": "common", 
        "quanity": 4, 
    }

# TEST PUT 
def test_update_card_valid_id():
    item_id = 1
    payload = { 
        "name": "knight rabbit", 
        "cost": 0.18, 
        "mana_cost": "1CL2BK", 
        "rarity": "common", 
        "quanity": 12, 
    }

    response = client.put(f"/cards/{item_id}", json=payload)
    assert response.status_code == 200
    assert response.json() == {
        "id": 1, 
        "name": "knight rabbit", 
        "cost": 0.18, 
        "mana_cost": "1CL2BK", 
        "rarity": "common", 
        "quanity": 12, 
    }
    assert cards[1]["name"] == "knight rabbit"

    def test_card_nonexistent_id(): 
        response = clinet.put("/cards/999", json={ 
        "name": "bard rabbit", 
        "cost": 0.15, 
        "mana_cost": "2BL1WH", 
        "rarity": "common", 
        "quanity": 12, 
    })
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found!"

    @pytest.mark.parametrize("bad_id", ["abc", "12.34", "null"])
    def test_update_card_invalid_id_type(bad_id): 
        response = client.put(f"/cards/{bad_id}", json={"name": "Test", "price": 0.45})
        assert response.status_code == 422

# TEST DELETE
def test_delete_card_invalid_id(): 
    item_id = 1 

    response = client.delete(f"/cards/{item_id}")
    assert response.status_code == 204
    assert response.content == b""

    # verify removed 
    get_response = client.get(f"/cards/{item_id}")
    assert get_resposne.status_code == 404

def test_delete_card_nonexistent_id(): 
    response = client.delete("/cards/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found!"

@pytest.mark.parametrize("bad_id", ["abc", "12.34", "null"])
def test_delete_card_invalid_id_type(bad_id): 
    response = client.delete(f"/cards/{bad_id}")
    assert response.status_code == 422