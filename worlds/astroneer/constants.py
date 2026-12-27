from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location
from rule_builder.rules import Has, Rule, CanReachLocation, CanReachRegion

if TYPE_CHECKING:
    from .world import AstroneerWorld

# Set a unique id to avoid conflicts with other worlds (these numbers aren't random, but could be)
ASTRONEER_ID = int("67" + "97" + "116" + "33" + "32" + "58" + "68")

# Astroneer's location which overides the game field
class AstroneerLocation(Location):
    game = "Astroneer"

# A dictionary that maps each location to an id
LOCATION_NAME_TO_ID = {
    # xx (location type)
    # 11 (missions)
    # MissionTrailhead01-Base
    "Planetfall": 111 + ASTRONEER_ID, # Trailhead01_1.1
    "Astroneering Bas(e)ics": 112 + ASTRONEER_ID, # Trailhead01_1.1.1
    "Breathing Space": 113 + ASTRONEER_ID, # Trailhead01_1.1.1a
    "Resourcing": 114 + ASTRONEER_ID, # Trailhead01_1.1.1b
    "Landfilling": 115 + ASTRONEER_ID, # Trailhead01_1.1.1c
    "Re-Tooling": 116 + ASTRONEER_ID, # Trailhead01_1.1.1d
    "Printing Up": 117 + ASTRONEER_ID, # Trailhead01_1.1.1.1
    # PowerMissionPathData
    "Powerful Problems": 118 + ASTRONEER_ID, # Trailhead01_1.1.1.1.1
    "Battery Backup": 119 + ASTRONEER_ID, # Trailhead01_1.1.1.1.1.1
    "Eyes On Lithium": 1110 + ASTRONEER_ID, # Trailhead01_1.1.1.1.1.1.1
    "Medium Battery": 1111 + ASTRONEER_ID, # Trailhead01_1.1.1.1.1.1.1.1
    "High Tech Spec": 1112 + ASTRONEER_ID, # Trailhead01_1.1.1.1.1.1.1.1.1 (that's a lot of 1s)
    # CraftingAndExplorationMissionPathData
    "Smelteringly Hot": 1113 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2
    "To Parts Unknown": 1114 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.1
    "Forward Progress": 1115 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.1.1
    "Safe as Houses": 1116 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.1.1.1
    "Talking Tungsten": 1117 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.2
    "Materials Matters": 1118 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.2.1
    "From Thin Air": 1119 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.2.1.1
    "Fuel for Thought": 1120 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.2.1.1.1
    "Composite Perfection": 1121 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.2.1.1.2
    "Movin' & Haulin'": 1122 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.3
    "Relocation Package": 1123 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.3.1
    "Shred, Scrap, Trade": 1124 + ASTRONEER_ID, # Trailhead01_1.1.1.1.2.3.1.1
    # ResearchMissionPathData
    "For Science!": 1125 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3
    "Take a Byte": 1126 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3.1
    "Advanced Explorer Kit": 1127 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3.1.1
    "Unlocked Potential": 1128 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3.1.1.1
    "Here We Go A Sampling": 1129 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3.2
    "Master of Unboxing": 1130 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3.2.1
    "Cracking Caches": 1131 + ASTRONEER_ID, # Trailhead01_1.1.1.1.3.3
    # AutomationMissionPathData
    "Arm Yourself!": 1132 + ASTRONEER_ID, # Trailhead01_1.1.1.1.4
    "Stuffed Storage": 1133 + ASTRONEER_ID, # Trailhead01_1.1.1.1.4.1
    "Unearthed": 1134 + ASTRONEER_ID, # Trailhead01_1.1.1.1.4.1.1
    # MissionTrailhead02-Gateways
    "Lights in the Distance": 1135 + ASTRONEER_ID, # Mission_2-1
    "Well, That's Weird": 1136 + ASTRONEER_ID, # Mission_2-2
    "A Core Concept": 1137 + ASTRONEER_ID, # Mission_2-3
    "There's Something Out There": 1138 + ASTRONEER_ID, # Mission_2-4
    "Multi-Core Processing": 1139 + ASTRONEER_ID, # Mission_2-5
    "Through the Looking Glass": 1140 + ASTRONEER_ID, # Mission_2-6
    # MissionTrailhead03-Wanderer
    "Echoes of the Past": 1141 + ASTRONEER_ID, # Mission_3-1
    "Chasing Signals": 1142 + ASTRONEER_ID, # Mission_3-2
    "Things to Remember": 1143 + ASTRONEER_ID, # Mission_3-3
    "When and Where?": 1144 + ASTRONEER_ID, # Mission_3-4
    # MissionTrailhead04-Vehicle
    "Prototype Recovery": 1145 + ASTRONEER_ID, # Vehicle1
    "Tracing the Transmission": 1146 + ASTRONEER_ID, # Vehicle2
    "Ingredient Investigations": 1147 + ASTRONEER_ID, # Vehicle3-1
    "Electrical Engineering": 1148 + ASTRONEER_ID, # Vehicle3-2
    "Onboarding": 1149 + ASTRONEER_ID, # Vehicle4
    "Vertical Thinking": 1150 + ASTRONEER_ID, # Vehicle5
    "Bootstrapping": 1151 + ASTRONEER_ID, # Vehicle6
    "Substance Selection": 1152 + ASTRONEER_ID, # Vehicle7-1
    "What The Thrust?": 1153 + ASTRONEER_ID, # Vehicle7-2
    "Further Refinement": 1154 + ASTRONEER_ID, # Vehicle8
    "Analysis Paralysis": 1155 + ASTRONEER_ID, # Vehicle9
    "Finished Product": 1156 + ASTRONEER_ID, # Vehicle10
    "Globe Trotting": 1157 + ASTRONEER_ID, # VehicleGlobe1
    # MissionTrailhead05-Snails
    "Bait & Switch": 1158 + ASTRONEER_ID, # Snails000
    "Strange Object": 1159 + ASTRONEER_ID, # Snails001
    "Jumper Cables": 1160 + ASTRONEER_ID, # Snails002
    "A Breath of Fresh Air": 1161 + ASTRONEER_ID, # Snails003
    "Know Thy Galastropod": 1162 + ASTRONEER_ID, # Snails004
    "Tracking Power": 1163 + ASTRONEER_ID, # Snails010
    "Galastropod Care": 1164 + ASTRONEER_ID, # Snails011
    "Signal Boost": 1165 + ASTRONEER_ID, # Snails020
    "Wholesome Produce": 1166 + ASTRONEER_ID, # Snails021
    "Overcharged": 1167 + ASTRONEER_ID, # Snails030
    "All Together Now": 1168 + ASTRONEER_ID, # Snails040
    "Final Entry": 1169 + ASTRONEER_ID, # Snails041
    # MissionSnails-Sylva
    "G. sylva: Shells": 1170 + ASTRONEER_ID, # Snails100
    "G. sylva: Terrarium": 1171 + ASTRONEER_ID, # Snails101
    "G. sylva: Recovery": 1172 + ASTRONEER_ID, # Snails102
    "G. sylva: Verification": 1173 + ASTRONEER_ID, # Snails103
    # MissionSnails-Desolo
    "G. desolo: Shells": 1174 + ASTRONEER_ID, # Snails200
    "G. desolo: Terrarium": 1175 + ASTRONEER_ID, # Snails201
    "G. desolo: Recovery": 1176 + ASTRONEER_ID, # Snails202
    "G. desolo: Verification": 1177 + ASTRONEER_ID, # Snails203
    # MissionSnails-Calidor
    "G. calidor: Shells": 1178 + ASTRONEER_ID, # Snails300
    "G. calidor: Terrarium": 1179 + ASTRONEER_ID, # Snails301
    "G. calidor: Recovery": 1180 + ASTRONEER_ID, # Snails302
    "G. calidor: Verification": 1181 + ASTRONEER_ID, # Snails303
    # MissionSnails-Vesania
    "G. vesania: Shells": 1182 + ASTRONEER_ID, # Snails400
    "G. vesania: Terrarium": 1183 + ASTRONEER_ID, # Snails401
    "G. vesania: Recovery": 1184 + ASTRONEER_ID, # Snails402
    "G. vesania: Verification": 1185 + ASTRONEER_ID, # Snails403
    # MissionSnails-Novus
    "G. novus: Shells": 1186 + ASTRONEER_ID, # Snails500
    "G. novus: Terrarium": 1187 + ASTRONEER_ID, # Snails501
    "G. novus: Recovery": 1188 + ASTRONEER_ID, # Snails502
    "G. novus: Verification": 1189 + ASTRONEER_ID, # Snails503
    # MissionSnails-Glacio
    "G. glacio: Shells": 1190 + ASTRONEER_ID, # Snails600
    "G. glacio: Terrarium": 1191 + ASTRONEER_ID, # Snails601
    "G. glacio: Recovery": 1192 + ASTRONEER_ID, # Snails602
    "G. glacio: Verification": 1193 + ASTRONEER_ID, # Snails603
    # MissionSnails-Atrox
    "G. atrox: Shells": 1194 + ASTRONEER_ID, # Snails700
    "G. atrox: Terrarium": 1195 + ASTRONEER_ID, # Snails701
    "G. atrox: Recovery": 1196 + ASTRONEER_ID, # Snails702
    "G. atrox: Verification": 1197 + ASTRONEER_ID, # Snails703
    # MissionTrailhead06-Railways
    "Digging Deeper": 1198 + ASTRONEER_ID, # Rails000
    # MissionRails-DepotA
    "Snow Piercer": 1199 + ASTRONEER_ID, # Rails001
    "Windup": 11100 + ASTRONEER_ID, # Rails002a
    "Logistical Chip": 11101 + ASTRONEER_ID, # Rails002b
    "Back On Track": 11102 + ASTRONEER_ID, # Rails003
    "Engine-uity": 11103 + ASTRONEER_ID, # Rails004a
    "All Aboard": 11104 + ASTRONEER_ID, # Rails004b
    "Reinstation": 11105 + ASTRONEER_ID, # Rails005
    "Site-ings": 11106 + ASTRONEER_ID, # Rails006
    "Better Freight Than Never": 11107 + ASTRONEER_ID, # Rails007a
    "Cooler Runnings": 11108 + ASTRONEER_ID, # Rails007b
    "Rubberstamp": 11109 + ASTRONEER_ID, # Rails008
    # MissionRails-DepotB
    "Curiouser And Curiouser": 11110 + ASTRONEER_ID, # Rails009
    "Sunrise": 11111 + ASTRONEER_ID, # Rails010a
    "Chipping In": 11112 + ASTRONEER_ID, # Rails010b
    "Manifestation": 11113 + ASTRONEER_ID, # Rails011
    "Pile On": 11114 + ASTRONEER_ID, # Rails012
    "Just The Facts": 11115 + ASTRONEER_ID, # Rails013a
    "They Belong In a Museum": 11116 + ASTRONEER_ID, # Rails013b
    "Logbook": 11117 + ASTRONEER_ID, # Rails014
    # MissionRails-DepotC
    "Travelling Companion": 11118 + ASTRONEER_ID, # Rails015
    "Discovery Train": 11119 + ASTRONEER_ID, # Rails016
    "Central Processing": 11120 + ASTRONEER_ID, # Rails017
    "Day & Night": 11121 + ASTRONEER_ID, # Rails018a
    "Dip Some Chips": 11122 + ASTRONEER_ID, # Rails018b
    "Un-arailable": 11123 + ASTRONEER_ID, # Rails019
    "Mystery Shrooms": 11124 + ASTRONEER_ID, # Rails020a
    "Singular Substance": 11125 + ASTRONEER_ID, # Rails020b
    "Training Complete": 11126 + ASTRONEER_ID, # Rails021
    # MissionTrailhead07-Chronos
    "HELP": 11127 + ASTRONEER_ID, # Chronos001
    "A Fault in the Stars": 11128 + ASTRONEER_ID, # Chronos002
    "Hi, I'm EVA": 11129 + ASTRONEER_ID, # Chronos002a
    "We Need to Talk": 11130 + ASTRONEER_ID, # Chronos002b
    "I Know You Like Missions": 11131 + ASTRONEER_ID, # Chronos002c
    "Controlled Fire(wall)": 11132 + ASTRONEER_ID, # Chronos002d
    "Behind the Curtain": 11133 + ASTRONEER_ID, # Chronos003
    "Time Out": 11134 + ASTRONEER_ID, # Chronos004
    "Files Missing": 11135 + ASTRONEER_ID, # Chronos005
    "Need Input": 11136 + ASTRONEER_ID, # Chronos005a
    "Memory Disassembly": 11137 + ASTRONEER_ID, # Chronos005b
    "Novus Roses": 11138 + ASTRONEER_ID, # Chronos006
    "Memory Fault: Peril": 11139 + ASTRONEER_ID, # Chronos007a
    "Memory Fragment: Peril": 11140 + ASTRONEER_ID, # Chronos007b
    "Memory Integration: Peril": 11141 + ASTRONEER_ID, # Chronos007c
    "What Was Lost": 11142 + ASTRONEER_ID, # Chronos007d
    "The Crash": 11143 + ASTRONEER_ID, # Chronos007e
    "You Are a Very Good Helper": 11144 + ASTRONEER_ID, # Chronos007f
    "There is More Bad News": 11145 + ASTRONEER_ID, # Chronos007g
    "Memory Fault: Discovery": 11146 + ASTRONEER_ID, # Chronos008a
    "Memory Fragment: Discovery": 11147 + ASTRONEER_ID, # Chronos008b
    "Memory Integration: Discovery": 11148 + ASTRONEER_ID, # Chronos008c
    "What Was Found": 11149 + ASTRONEER_ID, # Chronos008d
    "The Mind Bank and You": 11150 + ASTRONEER_ID, # Chronos008e
    "Echoes of Astroneers Past": 11151 + ASTRONEER_ID, # Chronos008f
    "Anyway, Our Mission": 11152 + ASTRONEER_ID, # Chronos008g
    "Memory Fault: Hope": 11153 + ASTRONEER_ID, # Chronos009a
    "Memory Fragment: Hope": 11154 + ASTRONEER_ID, # Chronos009b
    "Memory Integration: Hope": 11155 + ASTRONEER_ID, # Chronos009c
    "What Was Left Behind": 11156 + ASTRONEER_ID, # Chronos009d
    "Chronos Loves Reading": 11157 + ASTRONEER_ID, # Chronos009e
    "I Am a Fox": 11158 + ASTRONEER_ID, # Chronos009f
    "Almost There": 11159 + ASTRONEER_ID, # Chronos009g
    "Final Approval": 11160 + ASTRONEER_ID, # Chronos010
    "[ERROR]": 11161 + ASTRONEER_ID, # Chronos011
    "S-O-S": 11162 + ASTRONEER_ID, #Chronos012
    "So Long...": 11163 + ASTRONEER_ID, # Chronos013
    "...For Now": 11164 + ASTRONEER_ID, # Chronos014

    # 12 (gatway chambers)
    # Sylva
    "Sylva Gateway Chamber Activation x1": 121 + ASTRONEER_ID,
    "Sylva Gateway Chamber Activation x2": 122 + ASTRONEER_ID,
    "Sylva Gateway Chamber Activation x3": 123 + ASTRONEER_ID,
    "Sylva Gateway Chamber Activation x4": 124 + ASTRONEER_ID,
    "Sylva Gateway Chamber Activation x5": 125 + ASTRONEER_ID,
    "Sylva Gateway Chamber Activation x6": 126 + ASTRONEER_ID,
    # Desolo
    "Desolo Gateway Chamber Activation x1": 127 + ASTRONEER_ID,
    "Desolo Gateway Chamber Activation x2": 128 + ASTRONEER_ID,
    # Calidor
    "Calidor Gateway Chamber Activation x1": 129 + ASTRONEER_ID,
    "Calidor Gateway Chamber Activation x2": 1210 + ASTRONEER_ID,
    "Calidor Gateway Chamber Activation x3": 1211 + ASTRONEER_ID,
    "Calidor Gateway Chamber Activation x4": 1212 + ASTRONEER_ID,
    "Calidor Gateway Chamber Activation x5": 1213 + ASTRONEER_ID,
    "Calidor Gateway Chamber Activation x6": 1214 + ASTRONEER_ID,
    # Vesania
    "Vesania Gateway Chamber Activation x1": 1215 + ASTRONEER_ID,
    "Vesania Gateway Chamber Activation x2": 1216 + ASTRONEER_ID,
    "Vesania Gateway Chamber Activation x3": 1217 + ASTRONEER_ID,
    "Vesania Gateway Chamber Activation x4": 1218 + ASTRONEER_ID,
    "Vesania Gateway Chamber Activation x5": 1219 + ASTRONEER_ID,
    "Vesania Gateway Chamber Activation x6": 1220 + ASTRONEER_ID,
    # Novus
    "Novus Gateway Chamber Activation x1": 1221 + ASTRONEER_ID,
    "Novus Gateway Chamber Activation x2": 1222 + ASTRONEER_ID,
    # Glacio
    "Glacio Gateway Chamber Activation x1": 1223 + ASTRONEER_ID,
    "Glacio Gateway Chamber Activation x2": 1224 + ASTRONEER_ID,
    "Glacio Gateway Chamber Activation x3": 1225 + ASTRONEER_ID,
    "Glacio Gateway Chamber Activation x4": 1226 + ASTRONEER_ID,
    "Glacio Gateway Chamber Activation x5": 1227 + ASTRONEER_ID,
    "Glacio Gateway Chamber Activation x6": 1228 + ASTRONEER_ID,
    # Atrox
    "Atrox Gateway Chamber Activation x1": 1229 + ASTRONEER_ID,
    "Atrox Gateway Chamber Activation x2": 1230 + ASTRONEER_ID,
    "Atrox Gateway Chamber Activation x3": 1231 + ASTRONEER_ID,
    "Atrox Gateway Chamber Activation x4": 1232 + ASTRONEER_ID,
    "Atrox Gateway Chamber Activation x5": 1233 + ASTRONEER_ID,
    "Atrox Gateway Chamber Activation x6": 1234 + ASTRONEER_ID,

    # 13 (cores aka gateway engines)
    "Sylva's Core Activation": 131 + ASTRONEER_ID,
    "Desolo's Core Activation": 132 + ASTRONEER_ID,
    "Calidor's Core Activation": 133 + ASTRONEER_ID,
    "Vesania's Core Activation": 134 + ASTRONEER_ID,
    "Novus's Core Activation": 135 + ASTRONEER_ID,
    "Glacio's Core Activation": 136 + ASTRONEER_ID,
    "Atrox's Core Activation": 137 + ASTRONEER_ID,
}

# A dictionary that maps each item to an id
ITEM_NAME_TO_ID = {
    # xx (item type)
    # 11 (Filler)
    "Compound": 121 + ASTRONEER_ID,

    # 12 (traps) (reserved currently)

    # 13 (research catalog items)
    # Tier 1
    "Small Printer": 131 + ASTRONEER_ID, # unlocked by default
    "Packager": 132 + ASTRONEER_ID,
    "Leveling Block": 133 + ASTRONEER_ID,
    "Tapper": 13138 + ASTRONEER_ID,
    "Small Print Filter": 13139 + ASTRONEER_ID,
    "Tethers": 134 + ASTRONEER_ID, # unlocked by default
    "Oxygen Filters": 135 + ASTRONEER_ID, # unlocked by default
    "Oxygen Tank": 136 + ASTRONEER_ID,
    "Portable Oxygenator": 137 + ASTRONEER_ID,
    "Small Canister": 138 + ASTRONEER_ID, # unlocked by default
    "Beacon": 139 + ASTRONEER_ID, # unlocked by default
    "Worklight": 1310 + ASTRONEER_ID, # unlocked by default
    "Glowsticks": 1311 + ASTRONEER_ID,
    "Floodlight": 1312 + ASTRONEER_ID,
    "Small Generator": 1313 + ASTRONEER_ID, # unlocked by default
    "Power Cells": 1314 + ASTRONEER_ID,
    "Small Solar": 1315 + ASTRONEER_ID,
    "Small Wind Turbine": 1316 + ASTRONEER_ID,
    "Small Battery": 1317 + ASTRONEER_ID,
    "Boost Mod": 1318 + ASTRONEER_ID,
    "Wide Mod": 1319 + ASTRONEER_ID,
    "Narrow Mod": 1320 + ASTRONEER_ID,
    "Inhibitor Mod": 1321 + ASTRONEER_ID,
    "Alignment Mod": 1322 + ASTRONEER_ID,
    "Drill Mod 1": 1323 + ASTRONEER_ID,
    "Drill Mod 2": 1324 + ASTRONEER_ID,
    "Drill Mod 3": 1325 + ASTRONEER_ID,
    "Dynamite": 1326 + ASTRONEER_ID,
    "Fireworks": 1327 + ASTRONEER_ID,
    "Small Camera": 1328 + ASTRONEER_ID,
    "Small Trumpet Horn": 1329 + ASTRONEER_ID,
    "Holographic Figurine": 1330 + ASTRONEER_ID,
    "Terrain Analyzer": 1331 + ASTRONEER_ID,
    "Probe Scanner": 1332 + ASTRONEER_ID,
    "Solid-Fuel Jump Jet": 1333 + ASTRONEER_ID,
    "Hydrazine Jet Pack": 1334 + ASTRONEER_ID,
    "Hoverboard": 1335 + ASTRONEER_ID, # mission unlocked
    # Tier 2
    "Medium Printer": 1336 + ASTRONEER_ID, # unlocked by default
    "Oxygenator": 1337 + ASTRONEER_ID,
    "Medium Shredder": 1338 + ASTRONEER_ID,
    "Field Shelter": 1339 + ASTRONEER_ID,
    "Medium Print Filter": 13140 + ASTRONEER_ID,
    "Auto Arm": 1340 + ASTRONEER_ID,
    "Medium Resource Canister": 1341 + ASTRONEER_ID,
    "Medium Fluid & Soil Canister": 1342 + ASTRONEER_ID,
    "Medium Gas Canister": 1343 + ASTRONEER_ID,
    "Power Sensor": 1344 + ASTRONEER_ID,
    "Storage Sensor": 1345 + ASTRONEER_ID,
    "Battery Sensor": 1346 + ASTRONEER_ID,
    "Button Repeater": 1347 + ASTRONEER_ID,
    "Proximity Repeater": 1348 + ASTRONEER_ID,
    "Delay Repeater": 1349 + ASTRONEER_ID,
    "Count Repeater": 1350 + ASTRONEER_ID,
    "Power Extenders": 1351 + ASTRONEER_ID,
    "Power Switch": 1352 + ASTRONEER_ID,
    "Splitter": 1353 + ASTRONEER_ID,
    "Medium Generator": 1354 + ASTRONEER_ID,
    "Medium Solar Panel": 1355 + ASTRONEER_ID,
    "Medium Wind Turbine": 1356 + ASTRONEER_ID,
    "Medium Battery": 1357 + ASTRONEER_ID,
    "RTG": 1358 + ASTRONEER_ID,
    "Medium Platform A": 1359 + ASTRONEER_ID, # unlocked by default
    "Medium Platform B": 1360 + ASTRONEER_ID,
    "Medium Platform C": 1361 + ASTRONEER_ID,
    "Tall Platform": 1362 + ASTRONEER_ID,
    "Medium T-Platform": 13141 + ASTRONEER_ID,
    "Medium Stacked Platform": 13142 + ASTRONEER_ID,
    "Medium Storage": 1363 + ASTRONEER_ID, # unlocked by default
    "Medium Storage Silo": 1364 + ASTRONEER_ID,
    "Tall Storage": 1365 + ASTRONEER_ID,
    "Rover Seat": 1366 + ASTRONEER_ID, # unlocked by default
    "Tractor": 1367 + ASTRONEER_ID,
    "Trailer": 1368 + ASTRONEER_ID,
    "Medium Buggy Horn": 1369 + ASTRONEER_ID,
    "Winch": 1370 + ASTRONEER_ID,
    "Paver": 1371 + ASTRONEER_ID,
    "Drill Strength 1": 1372 + ASTRONEER_ID,
    "Drill Strength 2": 1373 + ASTRONEER_ID,
    "Drill Strength 3": 1374 + ASTRONEER_ID,
    "Solid-Fuel Thruster": 1375 + ASTRONEER_ID,
    "Hydrazine Thruster": 1376 + ASTRONEER_ID,
    "Rail Post Bundle": 1377 + ASTRONEER_ID,
    "Tall Rail Post Bundle": 1378 + ASTRONEER_ID,
    "Rail Junction Bundle": 1379 + ASTRONEER_ID,
    "Walkway Bundle": 13143 + ASTRONEER_ID,
    #"Fault Finder": 13144 + ASTRONEER_ID, # mission unlocked
    #"RUBY": 13 + ASTRONEER_ID, # mission unlocked
    "Icon Sign": 13145 + ASTRONEER_ID,
    "Robo Bonsai": 13146 + ASTRONEER_ID,
    "Snow Globe": 13147 + ASTRONEER_ID,
    "Ship in a Bottle": 13148 + ASTRONEER_ID,
    "Model Planet": 13149 + ASTRONEER_ID,
    "Lava Lamp": 13150 + ASTRONEER_ID,
    "Helmet Lava Lamp": 13151 + ASTRONEER_ID,
    "Simulated Aquarium": 13152 + ASTRONEER_ID,
    #"Mega-Deconstructor": 13 + ASTRONEER_ID, # mission unlocked
    "Tether Dropper": 13153 + ASTRONEER_ID,
    # Tier 3
    "Large Printer": 1380 + ASTRONEER_ID, # unlocked by default
    "Smelting Furnace": 1381 + ASTRONEER_ID,
    "Soil Centrifuge": 1382 + ASTRONEER_ID,
    "Chemistry Lab": 1383 + ASTRONEER_ID,
    "Atmospheric Condenser": 1384 + ASTRONEER_ID,
    "Large Print Filter": 13154 + ASTRONEER_ID,
    "Research Chamber": 1385 + ASTRONEER_ID, # unlocked by default
    #"EXO Request Platform": 1386 + ASTRONEER_ID, # unlocked by default and might not be relevent to a randomizer
    "Trade Platform": 1387 + ASTRONEER_ID,
    "Large Shredder": 1388 + ASTRONEER_ID,
    "Large Solar Panel": 1389 + ASTRONEER_ID,
    "Large Wind Turbine": 1390 + ASTRONEER_ID,
    "Large Battery": 13155 + ASTRONEER_ID,
    "Large Platform A": 1391 + ASTRONEER_ID, # unlocked by default
    "Large Platform B": 1392 + ASTRONEER_ID,
    "Large Platform C": 1393 + ASTRONEER_ID,
    "Large T-Platform": 1394 + ASTRONEER_ID,
    "Large Curved Platform": 1395 + ASTRONEER_ID,
    "Large Extended Platform": 1396 + ASTRONEER_ID,
    "Large Stacked Platform": 13156 + ASTRONEER_ID,
    "Large Resource Canister": 1397 + ASTRONEER_ID,
    "Large Storage": 1398 + ASTRONEER_ID,
    "Large Storage Silo A": 1399 + ASTRONEER_ID,
    "Large Storage Silo B": 13100 + ASTRONEER_ID,
    "Large Active Storage": 13101 + ASTRONEER_ID,
    "Large Gas Canister": 13157 + ASTRONEER_ID,
    "Large Fluid & Soil Canister": 13158 + ASTRONEER_ID,
    "Buggy": 13102 + ASTRONEER_ID,
    "Large Rover Seat": 13103 + ASTRONEER_ID,
    "Medium Rover": 13104 + ASTRONEER_ID,
    "VTOL": 13105 + ASTRONEER_ID, # mission unlocked
    "Crane": 13106 + ASTRONEER_ID,
    "Large Fog Horn": 13107 + ASTRONEER_ID,
    "Rail Engine": 13108 + ASTRONEER_ID,
    "Rail Car": 13109 + ASTRONEER_ID,
    "Recreational Sphere": 13110 + ASTRONEER_ID,
    # Tier 4
    "Shelter": 13111 + ASTRONEER_ID, # unlocked by default
    "Auto Extractor": 13112 + ASTRONEER_ID,
    "Extra Large Shredder": 13113 + ASTRONEER_ID,
    "Solar Array": 13114 + ASTRONEER_ID,
    "XL Wind Turbine": 13115 + ASTRONEER_ID,
    "Medium Sensor Arch": 13116 + ASTRONEER_ID,
    "XL Sensor Arch": 13117 + ASTRONEER_ID,
    "XL Sensor Canopy": 13118 + ASTRONEER_ID,
    "Large Sensor Ring": 13119 + ASTRONEER_ID,
    "Large Sensor Hoop A": 13120 + ASTRONEER_ID,
    "Large Sensor Hoop B": 13121 + ASTRONEER_ID,
    "XL Sensor Hoop A": 13122 + ASTRONEER_ID,
    "XL Sensor Hoop B": 13123 + ASTRONEER_ID,
    "Extra Large Platform A": 13124 + ASTRONEER_ID,
    "Extra Large Platform B": 13125 + ASTRONEER_ID,
    "Extra Large Platform C": 13126 + ASTRONEER_ID,
    "Extra Large Curved Platform": 13127 + ASTRONEER_ID,
    "XL Extended Platform": 13128 + ASTRONEER_ID,
    "Figurine Platform": 13129 + ASTRONEER_ID,
    "Extra Large Storage": 13130 + ASTRONEER_ID,
    "Large Rover": 13131 + ASTRONEER_ID,
    "Landing Pad": 13132 + ASTRONEER_ID,
    "Small Shuttle": 13133 + ASTRONEER_ID,
    "Medium Shuttle": 13134 + ASTRONEER_ID,
    "Large Shuttle": 13135 + ASTRONEER_ID,
    "Mega-Mini Training Shuttle": 13136 + ASTRONEER_ID, # mission unlocked
    "Rail Station": 13137 + ASTRONEER_ID,
}


def generate_rules_dictionary() -> dict[str, Rule[AstroneerWorld]]:
    """Generates the dictionary that contains all the base rules"""

    # Define all the rules
    # Raw resources
    has_organic_access: Rule = Has("organic deposit")
    has_compound_access: Rule = Has("compound deposit")
    has_resin_access: Rule = Has("resin deposit")
    has_clay_access: Rule = Has("clay deposit")
    has_quartz_access: Rule = Has("quartz deposit")
    has_ammonium_access: Rule = Has("ammonium deposit")
    has_graphite_access: Rule = Has("graphite deposit")
    has_laterite_access: Rule = Has("laterite deposit")
    has_astronium_access: Rule = Has("astronium deposit")
    has_sphalerite_access: Rule = Has("sphalerite deposit")
    has_wolframite_access: Rule = Has("wolframite deposit")
    has_malachite_access: Rule = Has("malachite deposit")
    has_lithium_access: Rule = Has("lithium deposit")
    has_hematite_access: Rule = Has("hematite deposit")
    has_titanite_access: Rule = Has("titanite deposit")

    # Gases
    has_hydrogen_access: Rule = Has("hydrogen atmosphere")
    has_argon_access: Rule = Has("argon atmosphere")
    has_methane_access: Rule = Has("methane atmosphere")
    has_nitrogen_access: Rule = Has("nitrogen atmosphere")
    has_sulfer_access: Rule = Has("sulfur atmosphere")
    has_helium_access: Rule = Has("helium atmosphere")

    # Tier 2
    has_small_printer_access: Rule = Has("Small Printer") & has_compound_access
    has_tier_2_print_access: Rule = has_small_printer_access
    has_medium_platform_a_access: Rule = Has("Medium Platform A") & has_resin_access & has_tier_2_print_access
    has_tier_2_use_access: Rule = has_medium_platform_a_access

    # Tier 3
    has_medium_printer_access: Rule = Has("Medium Printer") & has_compound_access & has_tier_2_print_access
    has_tier_3_print_access: Rule = has_medium_printer_access & has_tier_2_use_access
    has_large_platform_a_access: Rule = Has("Large Platform A") & has_resin_access & has_tier_3_print_access
    has_tier_3_use_access: Rule = has_large_platform_a_access

    # Sesearch
    has_research_chamber_access: Rule = Has("Research Chamber") & has_compound_access & has_resin_access & has_tier_3_print_access
    has_research_access: Rule = has_research_chamber_access & has_tier_3_use_access

    # Smelting
    has_smelting_furnace_access: Rule = Has("Smelting Furnace") & has_compound_access & has_resin_access & has_tier_3_print_access & has_research_access
    has_smelting_access: Rule = has_smelting_furnace_access & has_tier_3_use_access

    # Smelting resources
    has_carbon_access: Rule = has_organic_access & has_smelting_access
    has_ceramic_access: Rule = has_clay_access & has_smelting_access
    has_glass_access: Rule = has_quartz_access & has_smelting_access
    has_aluminum_access: Rule = has_laterite_access & has_smelting_access
    has_zinc_access: Rule = has_sphalerite_access & has_smelting_access
    has_tungsten_access: Rule = has_wolframite_access & has_smelting_access
    has_copper_access: Rule = has_malachite_access & has_smelting_access
    has_iron_access: Rule = has_hematite_access & has_smelting_access
    has_titanium_access: Rule = has_titanite_access & has_smelting_access

    # Chemistry
    has_chemistry_lab_access: Rule = Has("Chemistry Lab") & has_tier_3_print_access & has_research_access
    has_chemistry_access: Rule = has_chemistry_lab_access & has_tier_3_use_access

    # Long distance oxygen
    has_tether_access: Rule = Has("Tethers") & has_compound_access
    has_oxygen_filters_access: Rule = Has("Oxygen Filters") & has_resin_access
    has_long_distance_oxygen_access: Rule = has_tether_access | has_oxygen_filters_access

    # Exo chip
    has_explosive_powder_access: Rule = has_carbon_access & Has("sulfur atmosphere") & has_chemistry_access
    has_dynamite_access: Rule = Has("Dynamite") & has_research_access & has_explosive_powder_access
    has_exo_chip_access: Rule = has_dynamite_access & has_long_distance_oxygen_access

    # Tier 4
    has_large_printer_access: Rule = Has("Large Printer") & has_compound_access & has_tier_3_print_access
    has_tier_4_print_access: Rule = has_large_printer_access & has_tier_3_use_access
    has_extra_large_platform_a_access: Rule = Has("Extra Large Platform A") & has_iron_access & has_ceramic_access & has_tier_4_print_access & has_research_access
    has_extra_large_platform_c_access: Rule = Has("Extra Large Platform C") & has_resin_access & has_iron_access & has_tier_4_print_access & has_research_access
    has_tier_4_use_access: Rule = has_extra_large_platform_a_access | has_extra_large_platform_c_access

    # Scrap
    has_medium_shredder_access: Rule = Has("Medium Shredder") & has_iron_access & has_tier_2_print_access & (has_research_access | CanReachLocation("Relocation Package"))
    has_tungsten_carbide_access: Rule = has_chemistry_access & has_tungsten_access & has_carbon_access
    has_large_shredder_access: Rule = Has("Large Shredder") & has_tier_3_print_access & has_research_access & has_tungsten_carbide_access & has_iron_access & has_exo_chip_access
    has_steel_access: Rule = has_chemistry_access & has_iron_access & has_carbon_access & has_argon_access
    has_extra_large_shredder_access: Rule = Has("Extra Large Shredder") & has_tungsten_carbide_access & has_steel_access & has_exo_chip_access & has_tier_4_print_access & has_research_access
    has_shredding_access: Rule = (has_medium_shredder_access & has_tier_2_use_access) | (has_large_shredder_access & has_tier_3_use_access) | (has_extra_large_shredder_access & has_tier_4_use_access)
    has_scrap_access: Rule = has_shredding_access

    # Trading
    has_trade_platform_access: Rule = Has("Trade Platform") & has_tier_3_print_access & has_exo_chip_access & (has_research_access | CanReachLocation("Site-ings"))
    has_scrap_trading_access: Rule = has_trade_platform_access & has_tier_3_use_access & has_scrap_access
    has_astronium_trading_access: Rule = has_trade_platform_access & has_tier_3_use_access & has_astronium_access

    # Smelting revision
    has_portable_smelting_furnace_access: Rule = has_astronium_trading_access
    has_smelting_access: Rule = has_smelting_access | has_portable_smelting_furnace_access

    # Resources revisions
    has_organic_access: Rule = has_organic_access | has_scrap_trading_access
    has_compound_access: Rule = has_compound_access | has_scrap_trading_access
    has_resin_access: Rule = has_resin_access | has_scrap_trading_access
    has_clay_access: Rule = has_clay_access | has_scrap_trading_access
    has_quartz_access: Rule = has_quartz_access | has_scrap_trading_access
    has_ammonium_access: Rule = has_ammonium_access | has_scrap_trading_access
    has_graphite_access: Rule = has_graphite_access | has_scrap_trading_access
    has_laterite_access: Rule = has_laterite_access | has_scrap_trading_access
    has_sphalerite_access: Rule = has_sphalerite_access | has_scrap_trading_access
    has_wolframite_access: Rule = has_wolframite_access | has_scrap_trading_access
    has_malachite_access: Rule = has_malachite_access | has_scrap_trading_access
    has_lithium_access: Rule = has_lithium_access | has_scrap_trading_access
    has_hematite_access: Rule = has_hematite_access | has_scrap_trading_access
    has_titanite_access: Rule = has_titanite_access | has_scrap_trading_access

    has_carbon_access: Rule = has_organic_access & has_smelting_access
    has_ceramic_access: Rule = has_clay_access & has_smelting_access
    has_glass_access: Rule = has_quartz_access & has_smelting_access
    has_aluminum_access: Rule = has_laterite_access & has_smelting_access
    has_zinc_access: Rule = has_sphalerite_access & has_smelting_access
    has_tungsten_access: Rule = has_wolframite_access & has_smelting_access
    has_copper_access: Rule = has_malachite_access & has_smelting_access
    has_iron_access: Rule = has_hematite_access & has_smelting_access
    has_titanium_access: Rule = has_titanite_access & has_smelting_access

    has_exo_chip_access: Rule = has_exo_chip_access | has_astronium_trading_access

    has_tapper_access: Rule = Has("Tapper") & has_aluminum_access & has_research_access
    has_organic_access: Rule = has_organic_access | has_tapper_access

    # Chemistry
    has_rubber_access: Rule = has_organic_access & has_resin_access & has_chemistry_access
    has_plastic_access: Rule = has_carbon_access & has_compound_access & has_chemistry_access
    has_aluminum_alloy_access: Rule = has_aluminum_access & has_copper_access & has_chemistry_access
    has_tungsten_carbide_access: Rule = has_tungsten_access & has_carbon_access & has_chemistry_access
    has_hydrazine_access: Rule = (has_ammonium_access & has_hydrogen_access & has_chemistry_access) | has_astronium_trading_access
    has_graphene_access: Rule = has_graphite_access & has_hydrazine_access & has_chemistry_access
    has_diamond_access: Rule = has_graphene_access & has_chemistry_access
    has_silicone_access: Rule = has_resin_access & has_quartz_access & has_methane_access & has_chemistry_access
    has_explosive_powder_access: Rule = has_carbon_access & has_sulfer_access & has_chemistry_access
    has_steel_access: Rule = has_iron_access & has_carbon_access & has_argon_access & has_chemistry_access
    has_titanium_alloy_access: Rule = has_titanium_access & has_graphene_access & has_nitrogen_access & has_chemistry_access
    has_nanocarbon_alloy_access: Rule = has_titanium_alloy_access & has_steel_access & has_helium_access & has_chemistry_access

    # Tier 4 revision
    has_large_printer_access: Rule = Has("Large Printer") & has_compound_access & has_tier_3_print_access
    has_tier_4_print_access: Rule = has_large_printer_access & has_tier_3_use_access
    has_extra_large_platform_a_access: Rule = Has("Extra Large Platform A") & has_iron_access & has_ceramic_access & has_tier_4_print_access & has_research_access
    has_extra_large_platform_c_access: Rule = Has("Extra Large Platform C") & has_resin_access & has_iron_access & has_tier_4_print_access & has_research_access
    has_tier_4_use_access: Rule = has_extra_large_platform_a_access | has_extra_large_platform_c_access

    # Scrap revision
    has_medium_shredder_access: Rule = Has("Medium Shredder") & has_iron_access & has_tier_2_print_access & (has_research_access | CanReachLocation("Relocation Package"))
    has_large_shredder_access: Rule = Has("Large Shredder") & has_tier_3_print_access & has_research_access & has_tungsten_carbide_access & has_iron_access & has_exo_chip_access
    has_extra_large_shredder_access: Rule = Has("Extra Large Shredder") & has_tungsten_carbide_access & has_steel_access & has_exo_chip_access & has_tier_4_print_access & has_research_access
    has_scrap_access: Rule = (has_medium_shredder_access & has_tier_2_use_access) | (has_large_shredder_access & has_tier_3_use_access) | (has_extra_large_shredder_access & has_tier_4_use_access)

    # Long distance oxygen revision
    has_tether_access: Rule = Has("Tethers") & has_compound_access
    has_oxygen_filters_access: Rule = Has("Oxygen Filters") & has_resin_access
    has_long_distance_oxygen_access: Rule = has_tether_access | has_oxygen_filters_access

    # Auto arm use
    has_auto_arm_access: Rule = Has("Auto Arm") & has_aluminum_access & has_graphite_access & has_tier_2_print_access & has_research_access
    has_auto_arm_use_access: Rule = has_auto_arm_access & has_tier_2_use_access

    # Flight
    has_small_shuttle_access: Rule = Has("Small Shuttle") & has_aluminum_access & has_tier_4_print_access & has_research_access
    has_medium_shuttle_access: Rule = Has("Medium Shuttle") & has_aluminum_alloy_access & has_ceramic_access & has_tier_4_print_access & has_research_access
    has_large_shuttle_access: Rule = Has("Large Shuttle") & has_titanium_alloy_access & has_ceramic_access & has_exo_chip_access & has_tier_4_print_access & has_research_access
    has_solid_fuel_thruster_access: Rule = Has("Solid-Fuel Thruster") & has_aluminum_access & has_ammonium_access & has_tier_2_print_access & has_research_access
    has_hydrazine_thruster_access: Rule = Has("Hydrazine Thruster") & has_exo_chip_access & has_steel_access & has_tier_2_print_access & (has_research_access | CanReachLocation("Fuel for Thought"))
    has_flight_access: Rule = (has_small_shuttle_access | has_medium_shuttle_access | has_large_shuttle_access) & (has_solid_fuel_thruster_access | (has_hydrazine_thruster_access & has_hydrazine_access))

    # Atmospheric condensing
    has_atmospheric_condenser_access: Rule = Has("Atmospheric Condenser") & has_plastic_access & has_glass_access & has_iron_access & has_tier_3_print_access & has_research_access
    has_atmospheric_condensing_access: Rule = has_atmospheric_condenser_access & has_tier_3_use_access

    # Automatic power (automatic means that no player is needed)
    has_small_generator_access: Rule = Has("Small Generator") & has_compound_access
    has_medium_generator_access: Rule = Has("Medium Generator") & has_aluminum_access & has_tungsten_access & has_tier_2_print_access & (has_research_access | CanReachLocation("Talking Tungsten"))
    has_automatic_generator_use_access: Rule = (has_small_generator_access | (has_medium_generator_access & has_tier_2_use_access & has_smelting_access)) & has_auto_arm_use_access & has_tapper_access
    has_small_solar_access: Rule = Has("Small Solar") & has_copper_access & has_research_access
    has_small_wind_turbine_access: Rule = Has("Small Wind Turbine") & has_ceramic_access & has_research_access
    has_medium_solar_panel_access: Rule = Has("Medium Solar Panel") & has_copper_access & has_glass_access & has_tier_2_print_access & has_research_access
    has_medium_wind_turbine_access: Rule = Has("Medium Wind Turbine") & has_aluminum_access & has_ceramic_access & has_tier_2_print_access & has_research_access
    has_rtg_access: Rule = Has("RTG") & has_nanocarbon_alloy_access & has_lithium_access & has_tier_2_print_access & has_research_access
    has_large_solar_panel_access: Rule = Has("Large Solar Panel") & has_aluminum_alloy_access & has_glass_access & has_copper_access & has_tier_3_print_access & has_research_access
    has_large_wind_turbine_access: Rule = Has("Large Wind Turbine") & has_aluminum_alloy_access & has_glass_access & has_ceramic_access & has_tier_3_print_access & has_research_access
    has_solar_array_access: Rule = Has("Solar Array") & has_copper_access & has_glass_access & has_graphene_access & has_aluminum_alloy_access & has_tier_4_print_access & has_research_access
    has_xl_wind_turbine_access: Rule = Has("XL Wind Turbine") & has_iron_access & has_ceramic_access & has_graphene_access & has_aluminum_alloy_access & has_tier_4_print_access & has_research_access
    has_automatic_power_access: Rule = has_automatic_generator_use_access | has_small_solar_access | has_small_wind_turbine_access | (has_medium_solar_panel_access & has_tier_2_use_access) | (has_medium_wind_turbine_access & has_tier_2_use_access) | (has_rtg_access & has_tier_2_use_access) | (has_large_solar_panel_access & has_tier_3_use_access) | (has_large_wind_turbine_access & has_tier_3_use_access) | has_solar_array_access | has_xl_wind_turbine_access

    # Transportation
    has_rover_seat_access: Rule = Has("Rover Seat") & has_compound_access & has_tier_2_print_access
    has_tractor_access: Rule = Has("Tractor") & has_aluminum_access & has_tier_2_print_access & has_research_access
    has_trailer_access: Rule = Has("Trailer") & has_compound_access & has_aluminum_access & has_tier_2_print_access & (has_research_access | CanReachLocation("Movin' & Haulin'"))
    has_large_rover_seat_access: Rule = Has("Large Rover Seat") & has_plastic_access & has_compound_access & has_research_access
    has_medium_rover_access: Rule = Has("Medium Rover") & has_plastic_access & has_rubber_access & has_research_access
    has_large_rover_access: Rule = Has("Large Rover") & has_aluminum_access & has_rubber_access & has_exo_chip_access & has_tier_4_print_access & has_research_access

    # Drill mods
    has_drill_mod_1_access: Rule = Has("Drill Mod 1") & has_ceramic_access & has_research_access
    has_drill_mod_2_access: Rule = Has("Drill Mod 2") & has_tungsten_carbide_access & has_research_access
    has_drill_mod_3_access: Rule = Has("Drill Mod 3") & has_diamond_access & has_research_access
    has_drill_mod_access: Rule = has_drill_mod_1_access | has_drill_mod_2_access | has_drill_mod_3_access

    # Sylva gateway chamber activation (can reasonably activate the gateway chambers on sylva)
    has_sylva_gateway_portable_power_access: Rule = (has_small_solar_access | (has_small_generator_access & has_organic_access)) & has_long_distance_oxygen_access
    has_sylva_gateway_transportable_tractor_power_access: Rule = has_tractor_access & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access)
    has_sylva_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access | has_large_solar_panel_access)
    has_sylva_gateway_transportable_power_access: Rule = has_sylva_gateway_transportable_tractor_power_access | has_sylva_gateway_transportable_big_rover_power_access
    has_sylva_gateway_chamber_activation_access = has_sylva_gateway_portable_power_access | has_sylva_gateway_transportable_power_access

    # Desolo gateway chamber activation
    has_desolo_gateway_portable_power_access: Rule = (has_small_solar_access | (has_small_generator_access & has_organic_access)) & has_long_distance_oxygen_access
    has_desolo_gateway_transportable_tractor_power_access: Rule = has_tractor_access & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access)
    has_desolo_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access | has_large_solar_panel_access)
    has_desolo_gateway_transportable_power_access: Rule = has_desolo_gateway_transportable_tractor_power_access | has_desolo_gateway_transportable_big_rover_power_access
    has_desolo_gateway_chamber_activation_access = has_desolo_gateway_portable_power_access | has_desolo_gateway_transportable_power_access

    # Calidor gateway chamber activation
    has_calidor_gateway_portable_power_access: Rule = (has_small_solar_access | (has_small_generator_access & has_organic_access)) & has_long_distance_oxygen_access
    has_calidor_gateway_transportable_tractor_power_access: Rule = has_tractor_access & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access)
    has_calidor_gateway_transportable_trailer_power_access: Rule = (has_trailer_access & has_tractor_access) & has_rtg_access
    has_calidor_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access | has_large_solar_panel_access)
    has_calidor_gateway_transportable_power_access: Rule = has_calidor_gateway_transportable_tractor_power_access | has_calidor_gateway_transportable_big_rover_power_access | has_calidor_gateway_transportable_trailer_power_access
    has_calidor_gateway_chamber_activation_access = has_calidor_gateway_portable_power_access | has_calidor_gateway_transportable_power_access

    # Vesania gateway chamber activation
    has_vesania_gateway_portable_power_access: Rule = ((has_small_generator_access & has_organic_access)) & has_long_distance_oxygen_access
    has_vesania_gateway_transportable_tractor_power_access: Rule = has_tractor_access & (has_medium_generator_access & has_carbon_access)
    has_vesania_gateway_transportable_trailer_power_access: Rule = (has_trailer_access & has_tractor_access) & has_rtg_access
    has_vesania_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access | has_large_solar_panel_access)
    has_vesania_gateway_transportable_power_access: Rule = has_vesania_gateway_transportable_tractor_power_access | has_vesania_gateway_transportable_big_rover_power_access | has_vesania_gateway_transportable_trailer_power_access
    has_vesania_gateway_chamber_activation_access = has_vesania_gateway_portable_power_access | has_vesania_gateway_transportable_power_access

    # Novus gateway chamber activation
    has_novus_gateway_transportable_trailer_power_access: Rule = (has_trailer_access & has_tractor_access) & (has_medium_solar_panel_access | (has_medium_generator_access & has_carbon_access))
    has_novus_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_medium_solar_panel_access | has_rtg_access | has_large_solar_panel_access)
    has_novus_gateway_transportable_power_access: Rule = has_novus_gateway_transportable_big_rover_power_access | has_novus_gateway_transportable_trailer_power_access
    has_novus_gateway_chamber_activation_access = has_novus_gateway_transportable_power_access

    # Glacio gateway chamber activation
    has_glacio_gateway_transportable_trailer_power_access: Rule = (has_trailer_access & has_tractor_access) & (has_medium_generator_access & has_carbon_access)
    has_glacio_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_rtg_access)
    has_glacio_gateway_transportable_power_access: Rule = has_glacio_gateway_transportable_big_rover_power_access | has_glacio_gateway_transportable_trailer_power_access
    has_glacio_gateway_chamber_activation_access = has_glacio_gateway_transportable_power_access

    # Atrox gateway chamber activation
    has_atrox_gateway_transportable_trailer_power_access: Rule = (has_trailer_access & has_tractor_access) & (has_medium_generator_access & has_carbon_access)
    has_atrox_gateway_transportable_big_rover_power_access: Rule = ((has_medium_rover_access & (has_tractor_access | has_rover_seat_access)) | (has_large_rover_access & (has_tractor_access | has_rover_seat_access | has_large_rover_seat_access))) & ((has_medium_generator_access & has_carbon_access) | has_rtg_access)
    has_atrox_gateway_transportable_power_access: Rule = has_atrox_gateway_transportable_big_rover_power_access | has_atrox_gateway_transportable_trailer_power_access
    has_atrox_gateway_chamber_activation_access = has_atrox_gateway_transportable_power_access

    # Gateway chamber activation
    has_any_gateway_chamber_activation_access: Rule = (CanReachRegion("Sylva") & has_sylva_gateway_chamber_activation_access) | (CanReachRegion("Desolo") & has_desolo_gateway_chamber_activation_access) | (CanReachRegion("Calidor") & has_calidor_gateway_chamber_activation_access) | (CanReachRegion("Vesania") & has_vesania_gateway_chamber_activation_access) | (CanReachRegion("Novus") & has_novus_gateway_chamber_activation_access) | (CanReachRegion("Glacio") & has_glacio_gateway_chamber_activation_access) | (CanReachRegion("Atrox") & has_atrox_gateway_chamber_activation_access)

    # Core activation
    has_sylva_core_activation_access: Rule = has_drill_mod_access & has_sylva_gateway_chamber_activation_access & has_quartz_access
    has_desolo_core_activation_access: Rule = has_drill_mod_access & has_desolo_gateway_chamber_activation_access & has_zinc_access
    has_calidor_core_activation_access: Rule = has_drill_mod_access & has_calidor_gateway_chamber_activation_access & has_explosive_powder_access
    has_vesania_core_activation_access: Rule = has_drill_mod_access & has_vesania_gateway_chamber_activation_access & has_graphene_access
    has_novus_core_activation_access: Rule = has_drill_mod_access & has_novus_gateway_chamber_activation_access & has_silicone_access
    has_glacio_core_activation_access: Rule = has_drill_mod_access & has_glacio_gateway_chamber_activation_access & has_diamond_access
    has_atrox_core_activation_access: Rule = has_drill_mod_access & has_atrox_gateway_chamber_activation_access & has_hydrogen_access
    has_any_core_activation_access: Rule = has_sylva_core_activation_access | has_desolo_core_activation_access | has_calidor_core_activation_access | has_vesania_core_activation_access | has_novus_core_activation_access | has_glacio_core_activation_access | has_atrox_core_activation_access
    has_all_core_activation_access: Rule = has_sylva_core_activation_access & has_desolo_core_activation_access & has_calidor_core_activation_access & has_vesania_core_activation_access & has_novus_core_activation_access & has_glacio_core_activation_access & has_atrox_core_activation_access

    # Extraction
    has_auto_extractor_access: Rule = Has("Auto Extractor") & has_exo_chip_access & has_rubber_access & has_tungsten_carbide_access & has_steel_access & has_tier_4_print_access & has_research_access
    has_extraction_access: Rule = has_auto_extractor_access & has_automatic_power_access

    # Planet access stuff
    has_all_planets_access: Rule = CanReachRegion("Sylva") & CanReachRegion("Desolo") & CanReachRegion("Calidor") & CanReachRegion("Vesania") & CanReachRegion("Novus") & CanReachRegion("Glacio") & CanReachRegion("Atrox")

    # Other printables
    has_boost_mod_access: Rule = Has("Boost Mod") & has_zinc_access & has_research_access
    has_small_battery_access: Rule = Has("Small Battery") & has_zinc_access & has_research_access
    has_medium_battery_access: Rule = Has("Medium Battery") & has_zinc_access & has_research_access & has_tier_2_print_access
    has_packager_access: Rule = Has("Packager") & has_graphite_access & has_research_access
    has_medium_resource_canister_access: Rule = Has("Medium Resource Canister") & has_plastic_access & has_glass_access & has_research_access & has_tier_2_print_access
    has_probe_scanner_access: Rule = Has("Probe Scanner") & has_steel_access & has_research_access
    has_small_canister_access: Rule = Has("Small Canister") & has_resin_access
    has_small_trumpet_horn_access: Rule = Has("Small Trumpet Horn") & has_resin_access & (has_research_access | CanReachLocation("G. sylva: Terrarium"))
    has_rail_post_bundle_access: Rule = Has("Rail Post Bundle") & has_resin_access & has_aluminum_access & has_tier_2_print_access & (has_research_access | CanReachLocation("Back On Track"))
    has_rail_engine_access: Rule = Has("Rail Engine") & has_resin_access & has_aluminum_access & has_copper_access & has_tier_3_print_access & (has_research_access | CanReachLocation("Back On Track"))

    # Make the dictionary
    return {
        # Resources (has unlimited access to the resource)
        "Organic Access": has_organic_access,
        "Compound Access": has_compound_access,
        "Resin Access": has_resin_access,
        "Clay Access": has_clay_access,
        "Quartz Access": has_quartz_access,
        "Ammonium Access": has_ammonium_access,
        "Graphite Access": has_graphite_access,
        "Laterite Access": has_laterite_access,
        "Astronium Access": has_astronium_access,
        "Sphalerite Access": has_sphalerite_access,
        "Wolframite Access": has_wolframite_access,
        "Malachite Access": has_malachite_access,
        "Lithium Access": has_lithium_access,
        "Hematite Access": has_hematite_access,
        "Titanite Access": has_titanite_access,
        "Carbon Access": has_carbon_access,
        "Ceramic Access": has_ceramic_access,
        "Glass Access": has_glass_access,
        "Aluminum Access": has_aluminum_access,
        "Zinc Access": has_zinc_access,
        "Tungsten Access": has_tungsten_access,
        "Copper Access": has_copper_access,
        "Iron Access": has_iron_access,
        "Titanium Access": has_titanium_access,
        "Hydrogen Access": has_hydrogen_access,
        "Argon Access": has_argon_access,
        "Methane Access": has_methane_access,
        "Nitrogen Access": has_nitrogen_access,
        "Sulfer Access": has_sulfer_access,
        "Helium Access": has_helium_access,
        "Rubber Access": has_rubber_access,
        "Plastic Access": has_plastic_access,
        "Aluminum Alloy Access": has_aluminum_alloy_access,
        "Tungsten Carbide Access": has_tungsten_carbide_access,
        "Hydrazine Access": has_hydrazine_access,
        "Graphene Access": has_graphene_access,
        "Diamond Access": has_diamond_access,
        "Silicone Access": has_silicone_access,
        "Explosive Powder Access": has_explosive_powder_access,
        "Steel Access": has_steel_access,
        "Titanium Alloy Access": has_titanium_alloy_access,
        "Nanocarbon Alloy Access": has_nanocarbon_alloy_access,
        "EXO Chip Access": has_exo_chip_access,
        "Scrap Access": has_scrap_access,
        # Tier use access (can use things on said tier)
        "Tier 2 Access": has_tier_2_use_access,
        "Tier 3 Access": has_tier_3_use_access,
        "Tier 4 Access": has_tier_4_use_access,
        # Miscellaneous
        "Research Access": has_research_access, # has the ability to research things in the catalog
        "Long Distance Oxygen Access": has_long_distance_oxygen_access, # the ability to have oxygen far away from your base
        "Smelting Access": has_smelting_access, # has the ability to smelt resources
        "Chemistry Access": has_chemistry_access, # has the ability to use the chemical lab
        "Flight Access": has_flight_access, # has the ability to fly to other planets
        "Atmospheric Condensing Access": has_atmospheric_condensing_access, # has access to use the atmospheric condenser
        "Automatic Power Access": has_automatic_power_access, # has access to power without the need for a human outside of setup
        "Drill Mod Access": has_drill_mod_access, # has the ability to print and use one of the drill mods
        "Extraction Access": has_extraction_access, # has the ability to extract resources with the extractor
        "Shredding Access": has_shredding_access, # has the ability to shred something into scrap
        "All Planets Access": has_all_planets_access, # has the ability to travel to all planets
        # Gateway chambers' activation (can reasonably activate the gateway chamber)
        "Sylva Gatway Chamber Activation Access": has_sylva_gateway_chamber_activation_access,
        "Desolo Gatway Chamber Activation Access": has_desolo_gateway_chamber_activation_access,
        "Calidor Gatway Chamber Activation Access": has_calidor_gateway_chamber_activation_access,
        "Vesania Gatway Chamber Activation Access": has_vesania_gateway_chamber_activation_access,
        "Novus Gatway Chamber Activation Access": has_novus_gateway_chamber_activation_access,
        "Glacio Gatway Chamber Activation Access": has_glacio_gateway_chamber_activation_access,
        "Atrox Gatway Chamber Activation Access": has_atrox_gateway_chamber_activation_access,
        "Any Gateway Chamber Activation Access": has_any_gateway_chamber_activation_access, # can activate at least one gateway chamber
        # Cores (can reasonably activate the core)
        "Sylva Core Activation Access": has_sylva_core_activation_access,
        "Desolo Core Activation Access": has_desolo_core_activation_access,
        "Calidor Core Activation Access": has_calidor_core_activation_access,
        "Vesania Core Activation Access": has_vesania_core_activation_access,
        "Novus Core Activation Access": has_novus_core_activation_access,
        "Glacio Core Activation Access": has_glacio_core_activation_access,
        "Atrox Core Activation Access": has_atrox_core_activation_access,
        "Any Core Activation Access": has_any_core_activation_access, # can activate at least one core
        "All Cores Activation Access": has_all_core_activation_access, # can activate all cores
        # Printable items (has the ability to print the item)
        "Packager Access": has_packager_access,
        "Small Canister Access": has_small_canister_access,
        "Small Generator Access": has_small_generator_access,
        "Small Battery Access": has_small_battery_access,
        "Boost Mod Access": has_boost_mod_access,
        "Dynamite Access": has_dynamite_access,
        "Small Trumpet Horn Access": has_small_trumpet_horn_access,
        "Probe Scanner Access": has_probe_scanner_access,
        "Medium Printer Access": has_medium_printer_access,
        "Auto Arm Access": has_auto_arm_access,
        "Medium Resource Canister Access": has_medium_resource_canister_access,
        "Medium Solar Panel Access": has_medium_solar_panel_access,
        "Medium Wind Turbine Access": has_medium_wind_turbine_access,
        "Medium Battery Access": has_medium_battery_access,
        "RTG Access": has_rtg_access,
        "Tractor Access": has_tractor_access,
        "Rail Post Bundle Access": has_rail_post_bundle_access,
        "Smelting Furnace Access": has_smelting_furnace_access,
        "Rail Engine Access": has_rail_engine_access,
    }
