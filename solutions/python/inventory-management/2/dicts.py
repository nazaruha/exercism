"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """

    unique_items = list(dict.fromkeys(items))
    inventory = {}

    for item in unique_items:
        item_count = items.count(item)
        inventory[item] = item_count
        
    return inventory


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """

    items_to_inventory = create_inventory(items)

    for key, value in inventory.items():
        items_to_inventory[key] = items_to_inventory.get(key, 0) + value
        
    return items_to_inventory


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    items_to_inventory = create_inventory(items)

    for key, value in inventory.items():
        inventory[key] = value - items_to_inventory.get(key, 0)

        if inventory[key] < 0:
            inventory[key] = 0

    return inventory


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """

    inventory.pop(item, -1)

    return inventory


def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """

    variables_list = []

    for key, value in inventory.items():
        if value <= 0:
            continue

        variables_list.append((key, value))

    return variables_list