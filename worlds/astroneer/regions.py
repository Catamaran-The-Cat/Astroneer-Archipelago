from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import AstroneerWorld

# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).


def create_and_connect_regions(world: AstroneerWorld) -> None:
    create_all_regions(world)


def create_region(world: AstroneerWorld, region_name: str, parent_regions: list[Region] = [], couple_regions: list[Region] = []) -> \
Region:
    """
    Creates a region
    @param region_name is the name of the region to be created
    @param parent_regions is a list of the regions that connects to this
    @param couple_regions is a list of the regions that connects to this and this connects back to
    @return the region that is created
    """

    # Create the region
    region = Region(region_name, world.player, world.multiworld)

    # Connect the parent regions to it
    # for every parent
    for parent in parent_regions:
        # connect it
        parent.connect(region, f"{parent.name} to {region.name}")

    # Connect the couple regions to it and it back
    # for every couple
    for couple in couple_regions:
        # connect the couple to the region
        couple.connect(region, f"{couple.name} to {region.name}")
        # connect the region to the couple
        region.connect(region, f"{region.name} to {couple.name}")

    # Add them to the multiworld
    world.multiworld.regions.append(region)

    # Return the region that was created
    return region


def create_all_regions(world: AstroneerWorld) -> None:
    # Create the miscellaneous regions
    menu = create_region(world, "Menu")
    create_region(world, "Missions", parent_regions=[menu])

    # Create the planet regions
    sylva = create_region(world, "Sylva")
    desolo = create_region(world, "Desolo", couple_regions=[sylva])
    calidor = create_region(world, "Calidor", couple_regions=[sylva, desolo])
    vesania = create_region(world, "Vesania", couple_regions=[sylva, desolo, calidor])
    novus = create_region(world, "Novus", couple_regions=[sylva, desolo, calidor, vesania])
    glacio = create_region(world, "Glacio", couple_regions=[sylva, desolo, calidor, vesania, novus])
    create_region(world, "Atrox", couple_regions=[sylva, desolo, calidor, vesania, novus, glacio])

    # Connect the menu to the starting planet (sylva for now)
    menu.connect(sylva, f"Menu to Sylva")

    # Some regions may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    #if world.options.hammer:
    #    top_middle_room = Region("Top Middle Room", world.player, world.multiworld)
    #    regions.append(top_middle_room)
