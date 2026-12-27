from __future__ import annotations

from typing import TYPE_CHECKING

from .constants import AstroneerLocation, LOCATION_NAME_TO_ID, generate_rules_dictionary

from rule_builder.rules import Has, CanReachLocation, Rule, CanReachRegion

if TYPE_CHECKING:
    from .world import AstroneerWorld

# Generate the rules for use in the code
rules_dictionary = generate_rules_dictionary()

# A list containing all missions and their logic rules
# [["mission_name", ["prerequisite_mission_1", "prerequisite_mission_2"...], rule]...]
MISSIONS: list[tuple[str, list[str], Rule[AstroneerWorld] | None]] = [
    ("Planetfall", [], None),
    ("Astroneering Bas(e)ics", ["Planetfall"], None),
    ("Breathing Space", ["Astroneering Bas(e)ics"], None),
    ("Resourcing", ["Breathing Space"], None),
    ("Landfilling", ["Breathing Space"], None),
    ("Re-Tooling", ["Landfilling"], rules_dictionary["Boost Mod Access"] & rules_dictionary["Drill Mod Access"]),
    ("Printing Up", ["Resourcing"], rules_dictionary["Medium Printer Access"] & rules_dictionary["Tier 2 Access"]),
    ("Smelteringly Hot", ["Printing Up"], rules_dictionary["Smelting Furnace Access"] & rules_dictionary["Tier 3 Access"] & rules_dictionary["Laterite Access"]),
    ("Powerful Problems", ["Printing Up"], rules_dictionary["Small Generator Access"]),
    ("For Science!", ["Printing Up"], rules_dictionary["Research Access"]),
    ("Forward Progress", ["To Parts Unknown"], None), # to be determined
    ("Safe as Houses", ["Forward Progress"], None), # to be determined
    ("Battery Backup", ["Powerful Problems"], rules_dictionary["Small Battery Access"]), # to be verified
    ("Eyes On Lithium", ["Battery Backup"], Has("lithium deposit")),
    ("Medium Battery", ["Eyes On Lithium"], rules_dictionary["Medium Battery Access"]),
    ("High Tech Spec", ["Medium Battery"], rules_dictionary["RTG Access"]),
    ("Movin' & Haulin'", ["Smelteringly Hot"], rules_dictionary["Tractor Access"]),
    ("Materials Matters", ["Talking Tungsten"], rules_dictionary["Chemistry Access"] & ((rules_dictionary["Organic Access"] & rules_dictionary["Resin Access"]) | (rules_dictionary["Compound Access"] & rules_dictionary["Carbon Access"]))), # to be verified
    ("From Thin Air", ["Materials Matters"], rules_dictionary["Atmospheric Condensing Access"]),
    ("Composite Perfection", ["From Thin Air"], rules_dictionary["Chemistry Access"] & rules_dictionary["Steel Access"] & rules_dictionary["Helium Access"] & rules_dictionary["Titanium Alloy Access"]),
    ("Unearthed", ["Stuffed Storage"], rules_dictionary["Extraction Access"]),
    ("Arm Yourself!", ["Smelteringly Hot"], rules_dictionary["Auto Arm Access"]), # to be verified if it's use or only print
    ("To Parts Unknown", ["Smelteringly Hot"], rules_dictionary["Flight Access"]), # to be verified
    ("Fuel for Thought", ["From Thin Air"], rules_dictionary["Hydrazine Access"]), # to be verified if it's just create or obtain
    ("Talking Tungsten", ["Smelteringly Hot"], rules_dictionary["Smelting Access"] & rules_dictionary["Wolframite Access"]), # to be verified if you need to mine it as well
    ("Take a Byte", ["For Science!"], rules_dictionary["Research Access"]),
    ("Here We Go A Sampling", ["For Science!"], rules_dictionary["Long Distance Oxygen Access"]),
    ("Master of Unboxing", ["Here We Go A Sampling"], rules_dictionary["Long Distance Oxygen Access"]), # could be better rules
    ("Relocation Package", ["Movin' & Haulin'"], rules_dictionary["Packager Access"]),
    ("Advanced Explorer Kit", ["Take a Byte"], rules_dictionary["Research Access"]), # needs to be fixed
    ("Unlocked Potential", ["Advanced Explorer Kit"], rules_dictionary["Research Access"]),
    ("Shred, Scrap, Trade", ["Relocation Package"], rules_dictionary["Shredding Access"]),
    ("Stuffed Storage", ["Arm Yourself!"], rules_dictionary["Medium Resource Canister Access"]),
    ("Lights in the Distance", ["Astroneering Bas(e)ics"], rules_dictionary["Long Distance Oxygen Access"]),
    ("Well, That's Weird", ["Lights in the Distance"], rules_dictionary["Any Gateway Chamber Activation Access"]),
    ("A Core Concept", ["Well, That's Weird"], rules_dictionary["Any Core Activation Access"]),
    ("Multi-Core Processing", ["A Core Concept"], rules_dictionary["All Cores Activation Access"]),
    ("There's Something Out There", ["A Core Concept"], rules_dictionary["Flight Access"]),
    ("Through the Looking Glass", ["There's Something Out There"], rules_dictionary["All Cores Activation Access"]),
    ("Cracking Caches", ["Advanced Explorer Kit"], rules_dictionary["Dynamite Access"] & rules_dictionary["Long Distance Oxygen Access"]),
    ("Globe Trotting", [], rules_dictionary["Long Distance Oxygen Access"]),
    ("Echoes of the Past", ["From Thin Air"], rules_dictionary["Probe Scanner Access"]),
    ("Chasing Signals", ["Echoes of the Past"], rules_dictionary["Long Distance Oxygen Access"]),
    ("Things to Remember", ["Chasing Signals"], rules_dictionary["All Planets Access"]),
    ("When and Where?", ["Things to Remember"], None), # to be verified (I've never met the wanderer)
    ("Prototype Recovery", ["To Parts Unknown"], CanReachRegion("Desolo") & rules_dictionary["Dynamite Access"] & rules_dictionary["Long Distance Oxygen Access"]),
    ("Tracing the Transmission", ["Prototype Recovery"], None),
    ("Electrical Engineering", ["Tracing the Transmission"], rules_dictionary["Copper Access"] & rules_dictionary["Zinc Access"]),
    ("Ingredient Investigations", ["Tracing the Transmission"], rules_dictionary["Plastic Access"] & rules_dictionary["Aluminum Alloy Access"]),
    ("Onboarding", ["Electrical Engineering", "Ingredient Investigations"], None), # to be verified
    ("Vertical Thinking", ["Fuel for Thought"], CanReachRegion("Vesania") & rules_dictionary["Dynamite Access"] & rules_dictionary["Long Distance Oxygen Access"]),
    ("Bootstrapping", ["Vertical Thinking"], None),
    ("What The Thrust?", ["Bootstrapping"], rules_dictionary["Hydrogen Access"] & rules_dictionary["Nitrogen Access"]),
    ("Substance Selection", ["Bootstrapping"], rules_dictionary["Graphite Access"] & rules_dictionary["Titanium Access"] & rules_dictionary["Tungsten Access"]),
    ("Further Refinement", ["What The Thrust?", "Substance Selection"], rules_dictionary["Silicone Access"] & rules_dictionary["Tungsten Carbide Access"]),
    ("Analysis Paralysis", ["Further Refinement"], None),
    ("Finished Product", ["Analysis Paralysis"], None),
    ("Bait & Switch", ["Smelteringly Hot"], Has("sphalerite deposit")),
    ("Strange Object", ["Bait & Switch"], None), # to be verified if it's starting planet or sylva specific
    ("A Breath of Fresh Air", ["Strange Object"], None),
    ("Jumper Cables", ["Strange Object"], None), # to be verified (energy level)
    ("Know Thy Galastropod", ["A Breath of Fresh Air", "Jumper Cables"], None), # to be verified
    ("G. sylva: Shells", ["Know Thy Galastropod"], CanReachRegion("Sylva") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. sylva: Terrarium", ["G. sylva: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Zinc Access"]),
    ("G. sylva: Recovery", ["G. sylva: Terrarium"], None),
    ("G. sylva: Verification", ["G. sylva: Recovery"], None),
    ("Tracking Power", ["G. sylva: Verification"], None), # to be determined (energy level)
    ("Galastropod Care", ["G. sylva: Verification"], None),
    ("G. desolo: Shells", ["Tracking Power"], CanReachRegion("Desolo") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. desolo: Terrarium", ["G. desolo: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Tungsten Access"]),
    ("G. desolo: Recovery", ["G. desolo: Terrarium"], rules_dictionary["Small Trumpet Horn Access"]),
    ("G. desolo: Verification", ["G. desolo: Recovery"], None),
    ("G. calidor: Shells", ["Tracking Power"], CanReachRegion("Calidor") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. calidor: Terrarium", ["G. calidor: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Copper Access"]),
    ("G. calidor: Recovery", ["G. calidor: Terrarium"], rules_dictionary["Small Trumpet Horn Access"]),
    ("G. calidor: Verification", ["G. calidor: Recovery"], None),
    ("Wholesome Produce", ["G. desolo: Verification", "G. calidor: Verification"], None), # to be verified
    ("Signal Boost", ["G. desolo: Verification", "G. calidor: Verification"], rules_dictionary["EXO Chip Access"]),
    ("G. vesania: Shells", ["Signal Boost"], CanReachRegion("Vesania") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. vesania: Terrarium", ["G. vesania: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Lithium Access"]),
    ("G. vesania: Recovery", ["G. vesania: Terrarium"], rules_dictionary["Small Trumpet Horn Access"]),
    ("G. vesania: Verification", ["G. vesania: Recovery"], None),
    ("G. novus: Shells", ["Signal Boost"], CanReachRegion("Novus") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. novus: Terrarium", ["G. novus: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Iron Access"]),
    ("G. novus: Recovery", ["G. novus: Terrarium"], rules_dictionary["Small Trumpet Horn Access"]),
    ("G. novus: Verification", ["G. novus: Recovery"], None),
    ("Overcharged", ["G. vesania: Verification", "G. novus: Verification"], rules_dictionary["EXO Chip Access"]), # to be determined (energy level)
    ("G. glacio: Shells", ["Overcharged"], CanReachRegion("Glacio") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. glacio: Terrarium", ["G. glacio: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Argon Access"]),
    ("G. glacio: Recovery", ["G. glacio: Terrarium"], rules_dictionary["Small Trumpet Horn Access"]),
    ("G. glacio: Verification", ["G. glacio: Recovery"], None),
    ("G. atrox: Shells", ["Overcharged"], CanReachRegion("Atrox") & rules_dictionary["Long Distance Oxygen Access"]),
    ("G. atrox: Terrarium", ["G. atrox: Shells"], rules_dictionary["Small Canister Access"] & rules_dictionary["Helium Access"]),
    ("G. atrox: Recovery", ["G. atrox: Terrarium"], rules_dictionary["Small Trumpet Horn Access"]),
    ("G. atrox: Verification", ["G. atrox: Recovery"], None),
    ("All Together Now", ["G. glacio: Verification", "G. atrox: Verification"], None), # to be verified
    ("Final Entry", ["All Together Now"], None),
    ("Digging Deeper", ["Talking Tungsten"], Has("malachite deposit")),
    ("Snow Piercer", ["Digging Deeper"], CanReachRegion("Glacio")),
    ("Windup", ["Snow Piercer"], rules_dictionary["Medium Wind Turbine Access"]),
    ("Logistical Chip", ["Snow Piercer"], rules_dictionary["EXO Chip Access"]),
    ("Back On Track", ["Windup", "Logistical Chip"], None),
    ("Engine-uity", ["Back On Track"], rules_dictionary["Rail Engine Access"]), # to be verified if you get it from the previous mission
    ("All Aboard", ["Back On Track"], rules_dictionary["Rail Post Bundle Access"]),
    ("Reinstation", ["Engine-uity", "All Aboard"], None),
    ("Site-ings", ["Reinstation"], None),
    ("Better Freight Than Never", ["Site-ings"], None),
    ("Cooler Runnings", ["Site-ings"], None),
    ("Rubberstamp", ["Better Freight Than Never", "Cooler Runnings"], None),
    ("Curiouser And Curiouser", ["Rubberstamp"], CanReachRegion("Calidor")),
    ("Sunrise", ["Curiouser And Curiouser"], rules_dictionary["Medium Solar Panel Access"]),
    ("Chipping In", ["Curiouser And Curiouser"], rules_dictionary["EXO Chip Access"]),
    ("Manifestation", ["Sunrise", "Chipping In"], None),
    ("Pile On", ["Manifestation"], None),
    ("Just The Facts", ["Pile On"], None),
    ("They Belong In a Museum", ["Pile On"], rules_dictionary["Dynamite Access"]),
    ("Logbook", ["Just The Facts", "They Belong In a Museum"], None),
    ("Travelling Companion", ["Logbook"], rules_dictionary["EXO Chip Access"] & rules_dictionary["Aluminum Alloy Access"] & rules_dictionary["Tungsten Carbide Access"] & rules_dictionary["Copper Access"]),
    ("Discovery Train", ["Travelling Companion"], None),
    ("Central Processing", ["Discovery Train"], CanReachRegion("Sylva")),
    ("Day & Night", ["Central Processing"], rules_dictionary["Medium Wind Turbine Access"] & rules_dictionary["Medium Solar Panel Access"]),
    ("Dip Some Chips", ["Central Processing"], rules_dictionary["EXO Chip Access"]),
    ("Un-arailable", ["Day & Night", "Dip Some Chips"], None),
    ("Mystery Shrooms", ["Un-arailable"], None),
    ("Singular Substance", ["Un-arailable"], rules_dictionary["Astronium Access"]),
    ("Training Complete", ["Mystery Shrooms", "Singular Substance"], None),
    ("HELP", ["Composite Perfection", "Final Entry", "Training Complete"], None), # all the awakening missions need to be verified (maybe I shouldn't be making a complex mod for a game I haven't fully beaten)
    ("A Fault in the Stars", ["HELP"], None),
    ("Hi, I'm EVA", ["A Fault in the Stars"], None),
    ("We Need to Talk", ["Hi, I'm EVA"], None),
    ("I Know You Like Missions", ["We Need to Talk"], None),
    ("Controlled Fire(wall)", ["I Know You Like Missions"], rules_dictionary["Long Distance Oxygen Access"]),
    ("Behind the Curtain", ["Controlled Fire(wall)"], rules_dictionary["Flight Access"]),
    ("Time Out", ["Behind the Curtain"], None),
    ("Files Missing", ["Time Out"], None),
    ("Need Input", ["Files Missing"], None),
    ("Memory Disassembly", ["Need Input"], None),
    ("Novus Roses", ["Memory Disassembly"], CanReachRegion("Novus")),
    ("Memory Fault: Peril", ["Novus Roses"], CanReachRegion("Vesania")),
    ("Memory Fragment: Peril", ["Memory Fault: Peril"], None),
    ("Memory Integration: Peril", ["Memory Fragment: Peril"], None),
    ("What Was Lost", ["Memory Integration: Peril"], None),
    ("The Crash", ["What Was Lost"], None),
    ("You Are a Very Good Helper", ["The Crash"], None),
    ("There is More Bad News", ["You Are a Very Good Helper"], None),
    ("Memory Fault: Discovery", ["There is More Bad News"], CanReachRegion("Atrox")),
    ("Memory Fragment: Discovery", ["Memory Fault: Discovery"], None),
    ("Memory Integration: Discovery", ["Memory Fragment: Discovery"], None),
    ("What Was Found", ["Memory Integration: Discovery"], None),
    ("The Mind Bank and You", ["What Was Found"], None),
    ("Echoes of Astroneers Past", ["The Mind Bank and You"], None),
    ("Anyway, Our Mission", ["Echoes of Astroneers Past"], None),
    ("Memory Fault: Hope", ["Anyway, Our Mission"], CanReachRegion("Calidor")),
    ("Memory Fragment: Hope", ["Memory Fault: Hope"], None),
    ("Memory Integration: Hope", ["Memory Fragment: Hope"], None),
    ("What Was Left Behind", ["Memory Integration: Hope"], None),
    ("Chronos Loves Reading", ["What Was Left Behind"], None),
    ("I Am a Fox", ["Chronos Loves Reading"], None),
    ("Almost There", ["I Am a Fox"], None),
    ("Final Approval", ["Almost There"], None),
    ("[ERROR]", ["Final Approval"], None),
    ("S-O-S", ["[ERROR]"], None),
    ("So Long...", ["S-O-S"], None),
    ("...For Now", ["So Long..."], CanReachRegion("Sylva")),
]


def create_mission_locations(world: AstroneerWorld) -> None:
    """Creates all the mission locations and adds them to the Missions region"""

    # Grab the missions region
    missions_region = world.get_region("Missions")

    # Add all the missions to the region
    # for every mission
    for mission in MISSIONS:
        # add it
        missions_region.add_locations({mission[0]: LOCATION_NAME_TO_ID[mission[0]]}, AstroneerLocation)


def add_mission_rules(world: AstroneerWorld) -> None:
    """Adds all the rules to the missions taking into acount prerequisite missions"""
    
    # Add all the rules
    # for every mission
    for mission in MISSIONS:
        # get the mission location
        mission_location = world.get_location(mission[0])

        # check if there is a rule
        if mission[2] != None:
            # add the rule
            world.set_rule(mission_location, mission[2])

        # for every parent location
        for parent in mission[1]:
            # add a rule requiring that parent
            world.set_rule(mission_location, CanReachLocation(parent))
