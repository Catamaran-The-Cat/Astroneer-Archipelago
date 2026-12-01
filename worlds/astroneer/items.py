from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import AstroneerWorld

# Astroneer's unique ap id
from .constants import ITEM_NAME_TO_ID

# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {
    # true filler
    "Compound": ItemClassification.filler,
    # research catalog items
    "Small Printer": ItemClassification.progression,
    "Packager": ItemClassification.useful,
    "Leveling Block": ItemClassification.useful,
    "Tapper": ItemClassification.progression | ItemClassification.useful,
    "Small Print Filter": ItemClassification.useful,
    "Tethers": ItemClassification.progression | ItemClassification.useful,
    "Oxygen Filters": ItemClassification.progression | ItemClassification.useful,
    "Oxygen Tank": ItemClassification.useful,
    "Portable Oxygenator": ItemClassification.progression | ItemClassification.useful,
    "Small Canister": ItemClassification.progression | ItemClassification.useful,
    "Beacon": ItemClassification.useful,
    "Worklight": ItemClassification.filler,
    "Glowsticks": ItemClassification.progression | ItemClassification.useful,
    "Floodlight": ItemClassification.filler,
    "Small Generator": ItemClassification.progression | ItemClassification.useful,
    "Power Cells": ItemClassification.progression | ItemClassification.useful,
    "Small Solar": ItemClassification.progression | ItemClassification.useful,
    "Small Wind Turbine": ItemClassification.progression | ItemClassification.useful,
    "Small Battery": ItemClassification.progression | ItemClassification.useful,
    "Boost Mod": ItemClassification.useful,
    "Wide Mod": ItemClassification.useful,
    "Narrow Mod": ItemClassification.useful,
    "Inhibitor Mod": ItemClassification.useful,
    "Alignment Mod": ItemClassification.useful,
    "Drill Mod 1": ItemClassification.useful,
    "Drill Mod 2": ItemClassification.useful,
    "Drill Mod 3": ItemClassification.useful,
    "Dynamite": ItemClassification.progression,
    "Fireworks": ItemClassification.filler,
    "Small Camera": ItemClassification.filler,
    "Small Trumpet Horn": ItemClassification.filler,
    "Holographic Figurine": ItemClassification.filler,
    "Terrain Analyzer": ItemClassification.filler,
    "Probe Scanner": ItemClassification.progression,
    "Solid-Fuel Jump Jet": ItemClassification.useful,
    "Hydrazine Jet Pack": ItemClassification.useful,
    "Hoverboard": ItemClassification.useful,
    "Medium Printer": ItemClassification.progression,
    "Oxygenator": ItemClassification.progression,
    "Medium Shredder": ItemClassification.progression | ItemClassification.useful,
    "Field Shelter": ItemClassification.progression | ItemClassification.useful,
    "Medium Print Filter": ItemClassification.useful,
    "Auto Arm": ItemClassification.progression | ItemClassification.useful,
    "Medium Resource Canister": ItemClassification.useful,
    "Medium Fluid & Soil Canister": ItemClassification.useful,
    "Medium Gas Canister": ItemClassification.useful,
    "Power Sensor": ItemClassification.useful,
    "Storage Sensor": ItemClassification.useful,
    "Battery Sensor": ItemClassification.useful,
    "Button Repeater": ItemClassification.useful,
    "Proximity Repeater": ItemClassification.useful,
    "Delay Repeater": ItemClassification.useful,
    "Count Repeater": ItemClassification.useful,
    "Power Extenders": ItemClassification.useful,
    "Power Switch": ItemClassification.useful,
    "Splitter": ItemClassification.useful,
    "Medium Generator": ItemClassification.progression | ItemClassification.useful,
    "Medium Solar Panel": ItemClassification.progression | ItemClassification.useful,
    "Medium Wind Turbine": ItemClassification.progression | ItemClassification.useful,
    "Medium Battery": ItemClassification.progression | ItemClassification.useful,
    "RTG": ItemClassification.progression | ItemClassification.useful,
    "Medium Platform A": ItemClassification.progression | ItemClassification.useful,
    "Medium Platform B": ItemClassification.useful,
    "Medium Platform C": ItemClassification.useful,
    "Tall Platform": ItemClassification.progression | ItemClassification.useful,
    "Medium T-Platform": ItemClassification.progression | ItemClassification.useful,
    "Medium Stacked Platform": ItemClassification.progression | ItemClassification.useful,
    "Medium Storage": ItemClassification.useful | ItemClassification.progression,
    "Medium Storage Silo": ItemClassification.useful | ItemClassification.progression,
    "Tall Storage": ItemClassification.useful,
    "Rover Seat": ItemClassification.useful,
    "Tractor": ItemClassification.useful,
    "Trailer": ItemClassification.useful,
    "Medium Buggy Horn": ItemClassification.filler,
    "Winch": ItemClassification.useful,
    "Paver": ItemClassification.useful,
    "Drill Strength 1": ItemClassification.useful,
    "Drill Strength 2": ItemClassification.useful,
    "Drill Strength 3": ItemClassification.useful,
    "Solid-Fuel Thruster": ItemClassification.progression,
    "Hydrazine Thruster": ItemClassification.progression | ItemClassification.useful,
    "Rail Post Bundle": ItemClassification.progression | ItemClassification.useful,
    "Tall Rail Post Bundle": ItemClassification.progression | ItemClassification.useful,
    "Rail Junction Bundle": ItemClassification.progression | ItemClassification.useful,
    "Walkway Bundle": ItemClassification.progression | ItemClassification.useful,
    "Icon Sign": ItemClassification.filler,
    "Robo Bonsai": ItemClassification.filler,
    "Snow Globe": ItemClassification.filler,
    "Ship in a Bottle": ItemClassification.filler,
    "Model Planet": ItemClassification.filler,
    "Lava Lamp": ItemClassification.filler,
    "Helmet Lava Lamp": ItemClassification.filler,
    "Simulated Aquarium": ItemClassification.filler,
    "Tether Dropper": ItemClassification.useful,
    "Large Printer": ItemClassification.progression,
    "Smelting Furnace": ItemClassification.progression,
    "Soil Centrifuge": ItemClassification.progression | ItemClassification.useful,
    "Chemistry Lab": ItemClassification.progression,
    "Atmospheric Condenser": ItemClassification.progression,
    "Large Print Filter": ItemClassification.useful,
    "Research Chamber": ItemClassification.progression,
    "Trade Platform": ItemClassification.progression | ItemClassification.useful,
    "Large Shredder": ItemClassification.progression | ItemClassification.useful,
    "Large Solar Panel": ItemClassification.progression | ItemClassification.useful,
    "Large Wind Turbine": ItemClassification.progression | ItemClassification.useful,
    "Large Battery": ItemClassification.progression | ItemClassification.useful,
    "Large Platform A": ItemClassification.progression | ItemClassification.useful,
    "Large Platform B": ItemClassification.progression | ItemClassification.useful,
    "Large Platform C": ItemClassification.progression | ItemClassification.useful,
    "Large T-Platform": ItemClassification.progression | ItemClassification.useful,
    "Large Curved Platform": ItemClassification.progression | ItemClassification.useful,
    "Large Extended Platform": ItemClassification.progression | ItemClassification.useful,
    "Large Stacked Platform": ItemClassification.progression | ItemClassification.useful,
    "Large Resource Canister": ItemClassification.useful,
    "Large Storage": ItemClassification.progression | ItemClassification.useful,
    "Large Storage Silo A": ItemClassification.progression | ItemClassification.useful,
    "Large Storage Silo B": ItemClassification.progression | ItemClassification.useful,
    "Large Active Storage": ItemClassification.progression | ItemClassification.useful,
    "Large Gas Canister": ItemClassification.useful,
    "Large Fluid & Soil Canister": ItemClassification.useful,
    "Buggy": ItemClassification.useful,
    "Large Rover Seat": ItemClassification.useful,
    "Medium Rover": ItemClassification.useful,
    "VTOL": ItemClassification.useful,
    "Crane": ItemClassification.useful,
    "Large Fog Horn": ItemClassification.filler,
    "Rail Engine": ItemClassification.progression | ItemClassification.useful,
    "Rail Car": ItemClassification.progression | ItemClassification.useful,
    "Recreational Sphere": ItemClassification.useful,
    "Shelter": ItemClassification.progression | ItemClassification.useful,
    "Auto Extractor": ItemClassification.useful,
    "Extra Large Shredder": ItemClassification.progression | ItemClassification.useful,
    "Solar Array": ItemClassification.progression | ItemClassification.useful,
    "XL Wind Turbine": ItemClassification.progression | ItemClassification.useful,
    "Medium Sensor Arch": ItemClassification.useful,
    "XL Sensor Arch": ItemClassification.useful,
    "XL Sensor Canopy": ItemClassification.useful,
    "Large Sensor Ring": ItemClassification.useful,
    "Large Sensor Hoop A": ItemClassification.useful,
    "Large Sensor Hoop B": ItemClassification.useful,
    "XL Sensor Hoop A": ItemClassification.useful,
    "XL Sensor Hoop B": ItemClassification.useful,
    "Extra Large Platform A": ItemClassification.progression | ItemClassification.useful,
    "Extra Large Platform B": ItemClassification.progression | ItemClassification.useful,
    "Extra Large Platform C": ItemClassification.progression | ItemClassification.useful,
    "Extra Large Curved Platform": ItemClassification.progression | ItemClassification.useful,
    "XL Extended Platform": ItemClassification.progression | ItemClassification.useful,
    "Figurine Platform": ItemClassification.useful,
    "Extra Large Storage": ItemClassification.useful,
    "Large Rover": ItemClassification.useful,
    "Landing Pad": ItemClassification.useful,
    "Small Shuttle": ItemClassification.progression,
    "Medium Shuttle": ItemClassification.progression | ItemClassification.useful,
    "Large Shuttle": ItemClassification.progression | ItemClassification.useful,
    "Mega-Mini Training Shuttle": ItemClassification.progression,
    "Rail Station": ItemClassification.useful,
}


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class AstroneerItem(Item):
    game = "Astroneer"


# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.
def get_random_filler_item_name(world: AstroneerWorld) -> str:
    # APQuest has an option called "trap_chance".
    # This is the percentage chance that each filler item is a Math Trap instead of a Confetti Cannon.
    # For this purpose, we need to use a random generator.

    # IMPORTANT: Whenever you need to use a random generator, you must use world.random.
    # This ensures that generating with the same generator seed twice yields the same output.
    # DO NOT use a bare random object from Python's built-in random module.
    #if world.random.randint(0, 99) < world.options.trap_chance:
    #    return "Math Trap"
    return "Compound"


def create_item_with_correct_classification(world: AstroneerWorld, name: str) -> AstroneerItem:
    # Our world class must have a create_item() function that can create any of our items by name at any time.
    # So, we make this helper function that creates the item by name with the correct classification.
    # Note: This function's content could just be the contents of world.create_item in world.py directly,
    # but it seemed nicer to have it in its own function over here in items.py.
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    # It is perfectly normal and valid for an item's classification to differ based on the player's options.
    # In our case, Health Upgrades are only relevant to logic (and thus labeled as "progression") in hard mode.
    #if name == "Health Upgrade" and world.options.hard_mode:
        #classification = ItemClassification.progression

    return AstroneerItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


# With those two helper functions defined, let's now get to actually creating and submitting our itempool.
def create_all_items(world: AstroneerWorld) -> None:
    # This is the function in which we will create all the items that this world submits to the multiworld item pool.
    # There must be exactly as many items as there are locations.
    # In our case, there are either six or seven locations.
    # We must make sure that when there are six locations, there are six items,
    # and when there are seven locations, there are seven items.

    # A list containing all the default unlocked research catalog items.
    starting_research_catalog_items = ["Small Printer", "Tethers", "Oxygen Filters", "Small Canister", "Beacon",
                                       "Worklight", "Small Generator", "Medium Printer", "Medium Platform A",
                                       "Medium Storage", "Rover Seat", "Large Printer", "Research Chamber",
                                       "Large Platform A", "Shelter"]
    # A list containing all the non-default and non-mission unlocked research catalog items
    research_catalog_items = ["Packager", "Leveling Block", "Tapper", "Small Print Filter", "Oxygen Tank",
                              "Portable Oxygenator", "Glowsticks", "Floodlight", "Power Cells", "Small Solar",
                              "Small Wind Turbine", "Small Battery", "Boost Mod", "Wide Mod", "Narrow Mod",
                              "Inhibitor Mod", "Alignment Mod", "Drill Mod 1", "Drill Mod 2", "Drill Mod 3", "Dynamite",
                              "Fireworks", "Small Camera", "Small Trumpet Horn", "Holographic Figurine",
                              "Terrain Analyzer", "Probe Scanner", "Solid-Fuel Jump Jet", "Hydrazine Jet Pack",
                              "Oxygenator", "Medium Shredder", "Field Shelter", "Medium Print Filter", "Auto Arm",
                              "Medium Resource Canister", "Medium Fluid & Soil Canister", "Medium Gas Canister",
                              "Power Sensor", "Storage Sensor", "Battery Sensor", "Button Repeater",
                              "Proximity Repeater", "Delay Repeater", "Count Repeater", "Power Extenders",
                              "Power Switch", "Splitter", "Medium Generator", "Medium Solar Panel",
                              "Medium Wind Turbine", "Medium Battery", "RTG", "Medium Platform B", "Medium Platform C",
                              "Tall Platform", "Medium T-Platform", "Medium Stacked Platform", "Medium Storage Silo",
                              "Tall Storage", "Tractor", "Trailer", "Medium Buggy Horn", "Winch", "Paver",
                              "Drill Strength 1", "Drill Strength 2", "Drill Strength 3", "Solid-Fuel Thruster",
                              "Hydrazine Thruster", "Rail Post Bundle", "Tall Rail Post Bundle", "Rail Junction Bundle",
                              "Walkway Bundle", "Icon Sign", "Robo Bonsai", "Snow Globe", "Ship in a Bottle",
                              "Model Planet", "Lava Lamp", "Helmet Lava Lamp", "Simulated Aquarium", "Tether Dropper",
                              "Smelting Furnace", "Soil Centrifuge", "Chemistry Lab", "Atmospheric Condenser",
                              "Large Print Filter", "Trade Platform", "Large Shredder", "Large Solar Panel",
                              "Large Wind Turbine", "Large Battery", "Large Platform B", "Large Platform C",
                              "Large T-Platform", "Large Curved Platform", "Large Extended Platform",
                              "Large Stacked Platform", "Large Resource Canister", "Large Storage",
                              "Large Storage Silo A", "Large Storage Silo B", "Large Active Storage",
                              "Large Gas Canister", "Large Fluid & Soil Canister", "Buggy", "Large Rover Seat",
                              "Medium Rover", "Crane", "Large Fog Horn", "Rail Engine", "Rail Car",
                              "Recreational Sphere", "Auto Extractor", "Extra Large Shredder", "Solar Array",
                              "XL Wind Turbine", "Medium Sensor Arch", "XL Sensor Arch", "XL Sensor Canopy",
                              "Large Sensor Ring", "Large Sensor Hoop A", "Large Sensor Hoop B", "XL Sensor Hoop A",
                              "XL Sensor Hoop B", "Extra Large Platform A", "Extra Large Platform B",
                              "Extra Large Platform C", "Extra Large Curved Platform", "XL Extended Platform",
                              "Figurine Platform", "Extra Large Storage", "Large Rover", "Landing Pad", "Small Shuttle",
                              "Medium Shuttle", "Large Shuttle", "Rail Station"]

    # Initial definition of all the items to be added to the item pool
    itempool: list[Item] = []

    # Add all the non-mission and non-defualt research catalog items to the itempool
    # for every item
    for item in research_catalog_items:
        # create and add the item
        itempool.append(world.create_item(item))

    # Some items may only exist if the player enables certain options.
    # In our case, If the hammer option is enabled, the sixth item is the Hammer.
    # Otherwise, we add a filler Confetti Cannon.
    #if world.options.hammer:
        # Once again, it is important to stress that even though the Hammer doesn't always exist,
        # it must be present in the worlds item_name_to_id.
        # Whether it is actually in the itempool is determined purely by whether we create and add the item here.
        #itempool.append(world.create_item("Hammer"))

    # Archipelago requires that each world submits as many locations as it submits items.
    # This is where we can use our filler and trap items.
    # APQuest has two of these: The Confetti Cannon and the Math Trap.
    # (Unfortunately, Archipelago is a bit ambiguous about its terminology here:
    #  "filler" is an ItemClassification separate from "trap", but in a lot of its functions,
    #  Archipelago will use "filler" to just mean "an additional item created to fill out the itempool".
    #  "Filler" in this sense can technically have any ItemClassification,
    #  but most commonly ItemClassification.filler or ItemClassification.trap.
    #  Starting here, the word "filler" will be used to collectively refer to APQuest's Confetti Cannon and Math Trap,
    #  which are ItemClassification.filler and ItemClassification.trap respectively.)
    # Creating filler items works the same as any other item. But there is a question:
    # How many filler items do we actually need to create?
    # In regions.py, we created either six or seven locations depending on the "extra_starting_chest" option.
    # In this function, we have created five or six items depending on whether the "hammer" option is enabled.
    # We *could* have a really complicated if-else tree checking the options again, but there is a better way.
    # We can compare the size of our itempool so far to the number of locations in our world.

    # The length of our itempool is easy to determine, since we have it as a list.
    number_of_items = len(itempool)

    # The number of locations is also easy to determine, but we have to be careful.
    # Just calling len(world.get_locations()) would report an incorrect number, because of our *event locations*.
    # What we actually want is the number of *unfilled* locations. Luckily, there is a helper method for this:
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    # Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # Finally, we create that many filler items and add them to the itempool.
    # To create our filler, we could just use world.create_item("Confetti Cannon").
    # But there is an alternative that works even better for most worlds, including APQuest.
    # As discussed above, our world must have a get_filler_item_name() function defined,
    # which must return the name of an infinitely repeatable filler item.
    # Defining this function enables the use of a helper function called world.create_filler().
    # You can just use this function directly to create as many filler items as you need to complete your itempool.
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    # But... is that the right option for your game? Let's explore that.
    # For some games, the concepts of "regular itempool filler" and "additionally created filler" are different.
    # These games might want / require specific amounts of specific filler items in their regular pool.
    # To achieve this, they will have to intentionally create the correct quantities using world.create_item().
    # They may still use world.create_filler() to fill up the rest of their itempool with "repeatable filler",
    # after creating their "specific quantity" filler and still having room left over.

    # But there are many other games which *only* have infinitely repeatable filler items.
    # They don't care about specific amounts of specific filler items, instead only caring about the proportions.
    # In this case, world.create_filler() can just be used for the entire filler itempool.
    # APQuest is one of these games:
    # Regardless of whether it's filler for the regular itempool or additional filler for item links / etc.,
    # we always just want a Confetti Cannon or a Math Trap depending on the "trap_chance" option.
    # We defined this behavior in our get_random_filler_item_name() function, which in world.py,
    # we'll bind to world.get_filler_item_name(). So, we can just use world.create_filler() for all of our filler.

    # Anyway. With our world's itempool finalized, we now need to submit it to the multiworld itempool.
    # This is how the generator actually knows about the existence of our items.
    world.multiworld.itempool += itempool

    # Sometimes, you might want the player to start with certain items already in their inventory.
    # These items are called "precollected items".
    # They will be sent as soon as they connect for the first time (depending on your client's item handling flag).
    # Players can add precollected items themselves via the generic "start_inventory" option.
    # If you want to add your own precollected items, you can do so via world.push_precollected().

    # Add all the starting catalog items
    # for every item
    for starting_item in starting_research_catalog_items:
        # make it an item and add it to your starting items
        item = world.create_item(starting_item)
        world.push_precollected(item)
