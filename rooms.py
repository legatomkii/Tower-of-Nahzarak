#imports


#rooms - keys for directions to other rooms, keys for items to collect, or keys for description to print when entering the room.
rooms = {
    "Outside": {
        "north": "Foyer",
        "description": "You are outside."
        },
    "Foyer": {
        "south": "Outside",
        "west": "Livery Stables",
        "east": "Servant's Quarters",
        "north": "Grand Ballroom",
        "description": "What appears to have once been a glorious grand staircase fills this room, with a fine but dusty and well-trod carpet running up the center as tarnished silver sconces jut from the walls, their candles still alight. \nTo the south appears the main doors. \nTo the west appear to be some heavy doors that likely lead to a stable of some kind. \nTo the east is a plain looking wooden door. \nTo the north, at the top of the stairs, are two grandiose and elegantly crafted doors, coated in a layer of dust."
        },
    "Livery Stables": {
        "east": "Foyer",
        "upstairs": "Kitchen",
        "description with item": "You enter the heavy wooden doors and see what appears to been the bones of many stablehands scattered about the cobblestones. \nThe central stables area appears empty, with a small smithy near some woodens stairs heading upwards. \nOn the anvil of the smithy is what appears to be an iron sword. \nTo the east is the Foyer. \nThe stairs lead upwards, though it's unclear where to.",
        "description": "You enter the heavy wooden doors and see what appears to been the bones of many stablehands scattered about the cobblestones. \nThe central stables area appears empty, with a small smithy near some woodens stairs heading upwards. \nThe smithy's anvil lies bare. \nTo the east is the Foyer. \nThe stairs lead upwards, though it's unclear where to.",
        "item": "sword"
        },
    "Servant's Quarters": {
        "west": "Foyer",
        "upstairs": "Guest's Chambers",
        "description": "The remains of simple beds and lodgings line the walls here, with a large table running down the center of the room. \nMoldy laundry buckets and what appear to have once been dishwashing stations are here, as well as rotted cabinets and broken storage chests.\nThe foyer lies through the door to the west. \nUp the stairs appears to be the servants' access to the Guest Chambers."  
        },
    "Kitchen": {
        "downstairs": "Livery Stables",
        "north": "Banquet Hall",
        "description": "Filler Description"
        },
    "Banquet Hall": {
        "south": "Kitchen",
        "east": "Grand Ballroom",
        "description": "Filler Description"
        },
    "Grand Ballroom": {
        "west": "Banquet Hall",
        "south": "Foyer",
        "upstairs": "Lower Mezzanine",
        "description": "Filler Description"
        },
    "Lower Mezzanine": {
        "downstairs": "Grand Ballroom",
        "upstairs": "Upper Mezzanine",
        "west": "Theater",
        "north": "Guest's Chambers",
        "description": "Filler Description"
        },
    "Guest's Chambers": {
        "south": "Lower Mezzanine",
        "east": "Master's Chambers",
        "downstairs": "Servant's Quarters",
        "description": "Several rooms line this hallway, with the remains of what appear to have been lavish furnishings and decorations. \nA staircase leads downstairs to the servants' quarters. \nTo the east is a large and ornate door, even though it may be dulled and faded it is markedly higher quality than the others. \nTo the north is a pair of double doors."
        },
    "Master's Chambers": {
        "west": "Guest's Chambers",
        "description": "Filler Description"
        },
    "Theater": {
        "east": "Lower Mezzanine",
        "west": "Backstage",
        "description": "Filler Description"
        },
    "Backstage": {
        "east": "Theater",
        "description": "Filler Description"
        },
    "Upper Mezzanine": {
        "downstairs": "Lower Mezzanine",
        "south": "Master's Terrace",
        "description": "Filler Description"
        },
    "Master's Terrace": {
        "north": "Upper Mezzanine",
        "south": "Library 1F",
        "description": "Filler Description"
        },
    "Library 1F": {
        "north": "Upper Mezzanine",
        "upstairs": "Library 2F",
        "description": "Filler Description"
        },
    "Library 2F": {
        "downstairs": "Library 1F",
        "upstairs": "Library 3F",
        "description": "Filler Description"
        },
    "Library 3F": {
        "downstairs": "Library 2F",
        "south": "Menagerie",
        "description": "Filler Description"
        },
    "Menagerie": {
        "north": "Library 3F" ,
        "description": "Filler Description"
        }
    }