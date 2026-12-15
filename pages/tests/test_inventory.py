import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_inventory_access(authenticated_browser):
    assert authenticated_browser.current_url == "https://www.saucedemo.com/inventory.html"


@pytest.mark.parametrize("products, expected_count", [
    (
        ["sauce-labs-backpack"],
        1,
    ),
    (
        ["sauce-labs-backpack", "sauce-labs-bike-light"],
        2,
    ),
    (
        ["sauce-labs-backpack", "sauce-labs-bike-light", "sauce-labs-bolt-t-shirt"],
        3,
    ),
])
def test_add_product_to_cart(authenticated_browser, products, expected_count):
    inventory_page = InventoryPage(authenticated_browser)

    for product in products:
        inventory_page.add_product_to_cart(product)

    assert inventory_page.get_cart_count() == expected_count


def test_remove_product_from_cart(authenticated_browser):
    inventory_page = InventoryPage(authenticated_browser)

    inventory_page.add_product_to_cart("sauce-labs-backpack")
    inventory_page.add_product_to_cart("sauce-labs-bike-light")
    assert inventory_page.get_cart_count() == 2

    inventory_page.remove_product_from_cart("sauce-labs-backpack")

    assert inventory_page.get_cart_count() == 1
    
    inventory_page.open_cart()
    cart_page = CartPage(authenticated_browser)

    assert cart_page.get_product_names() == ["Sauce Labs Bike Light"]
    

def test_start_checkout_from_cart(authenticated_browser):
    inventory_page = InventoryPage(authenticated_browser)
    inventory_page.add_product_to_cart("sauce-labs-backpack")
    inventory_page.open_cart()

    cart_page = CartPage(authenticated_browser)
    cart_page.start_checkout()

    checkout_page = CheckoutPage(authenticated_browser)
    assert checkout_page.is_title_displayed(
        "Checkout: Your Information"
        )
    

def test_checkout_requires_postal_code(authenticated_browser):
    inventory_page = InventoryPage(authenticated_browser)
    inventory_page.add_product_to_cart("sauce-labs-backpack")
    inventory_page.open_cart()

    cart_page = CartPage(authenticated_browser)
    cart_page.start_checkout()

    checkout_page = CheckoutPage(authenticated_browser)
    checkout_page.fill_information("Jesse", "Huerta", "")
    checkout_page.click_continue()

    assert checkout_page.get_error_message() == "Error: Postal Code is required"
    
    
def test_complete_purchase(authenticated_browser):
    inventory_page = InventoryPage(authenticated_browser)
    inventory_page.add_product_to_cart("sauce-labs-backpack")
    inventory_page.open_cart()

    cart_page = CartPage(authenticated_browser)
    cart_page.start_checkout()

    checkout_page = CheckoutPage(authenticated_browser)
    checkout_page.fill_information("Jesse", "Huerta", "01000")
    checkout_page.click_continue()

    assert checkout_page.is_title_displayed(
        "Checkout: Overview"
        )

    checkout_page.click_finish()

    assert checkout_page.get_confirmation_message() == "Thank you for your order!"