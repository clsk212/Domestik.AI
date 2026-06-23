from .services.shopping_service import ShoppingService
from .data.crud import InMemoryStore


def test_add_item_to_shopping_list():
    store = InMemoryStore()
    service = ShoppingService(store)

    result = service.add_item(
        household_id="home-1",
        name="leche",
        quantity=1,
        category="comida",
    )

    assert result["name"] == "leche"
    assert result["quantity"] == 1
    assert result["category"] == "comida"

    items = service.list_items(household_id="home-1")
    assert len(items) == 1
    assert items[0]["name"] == "leche"