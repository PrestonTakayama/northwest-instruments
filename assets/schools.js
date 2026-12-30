// The schools on the home page map. Built by make_site.py from schools_data.py.
// x and y are where the town sits on the map. got is [text, kind, count].
const MAP_W = 900, MAP_H = 608;
const SCHOOLS = [
 {
  "name": "Palouse",
  "slug": "palouse",
  "school": "Garfield-Palouse School District",
  "leader": "Mr. Matt Zook",
  "side": "above",
  "x": 853,
  "y": 362,
  "got": [
   [
    "1 Yamaha Keyboard",
    "keys"
   ],
   [
    "4 bongo drums",
    "drum"
   ],
   [
    "10 music books"
   ],
   [
    "5 clarinets",
    "clarinet",
    5
   ],
   [
    "1 trumpet",
    "trumpet",
    1
   ],
   [
    "6 music stands"
   ],
   [
    "1 trombone",
    "trombone",
    1
   ],
   [
    "1 snare drum",
    "drum"
   ],
   [
    "4 alto sax",
    "sax",
    4
   ],
   [
    "2 hand tambourines"
   ],
   [
    "4 flutes",
    "flute",
    4
   ],
   [
    "1 guitar"
   ]
  ],
  "thumb": "photos/small/palouse-top.jpg"
 },
 {
  "name": "Othello",
  "slug": "othello",
  "school": "McFarland Middle School",
  "leader": "Mr. William Lutey",
  "side": "right",
  "x": 627,
  "y": 375,
  "got": [
   [
    "3 saxophones",
    "sax",
    3
   ],
   [
    "2 flutes",
    "flute",
    2
   ],
   [
    "3 clarinets",
    "clarinet",
    3
   ],
   [
    "1 trombone",
    "trombone",
    1
   ],
   [
    "4 bongos",
    "drum"
   ],
   [
    "1 keyboard",
    "keys"
   ],
   [
    "4 music stands"
   ],
   [
    "4 triangles"
   ]
  ],
  "thumb": "photos/small/othello-top.jpg"
 },
 {
  "name": "Kittitas",
  "slug": "kittitas",
  "school": "Kittitas School District",
  "leader": "Ms. Beckie Griswold",
  "side": "right",
  "x": 494,
  "y": 350,
  "got": [
   [
    "2 trumpets",
    "trumpet",
    2
   ],
   [
    "4 music stands"
   ],
   [
    "4 alto saxes",
    "sax",
    4
   ],
   [
    "4 clarinets",
    "clarinet",
    4
   ],
   [
    "4 flutes",
    "flute",
    4
   ],
   [
    "1 piccolo"
   ],
   [
    "Temple Blocks"
   ],
   [
    "Gong and mallet"
   ],
   [
    "1 tenor sax",
    "sax",
    1
   ],
   [
    "2 trombones",
    "trombone",
    2
   ]
  ],
  "thumb": "photos/small/kittitas-top.jpg"
 },
 {
  "name": "Thorp",
  "slug": "thorp",
  "school": "Thorp School District",
  "leader": "Mr. Searles",
  "side": "left",
  "x": 466,
  "y": 337,
  "got": [
   [
    "Concert Toms Pearl",
    "drum"
   ],
   [
    "Suspended cymbal"
   ],
   [
    "Tenor Sax",
    "sax",
    1
   ],
   [
    "2 piccolos"
   ],
   [
    "2 concert snare drums",
    "drum"
   ],
   [
    "2 alto Sax",
    "sax",
    2
   ],
   [
    "16 Castanets"
   ],
   [
    "3 ukuleles"
   ],
   [
    "Ukulele cases"
   ]
  ],
  "thumb": "photos/small/thorp-top.jpg"
 },
 {
  "name": "Winlock",
  "slug": "winlock",
  "school": "Winlock Middle and High School",
  "leader": "Mr. Jason Kochis",
  "side": "right",
  "x": 223,
  "y": 428,
  "got": [
   [
    "6 flutes",
    "flute",
    6
   ],
   [
    "4 trumpets",
    "trumpet",
    4
   ],
   [
    "2 trombones",
    "trombone",
    2
   ],
   [
    "1 alto saxophone",
    "sax",
    1
   ]
  ],
  "thumb": "photos/small/winlock-top.jpg"
 },
 {
  "name": "Castle Rock",
  "slug": "castle-rock",
  "school": "Castle Rock Middle and High School",
  "leader": "Ms. Ericka Preslicka",
  "side": "right",
  "x": 226,
  "y": 462,
  "got": [
   [
    "2 trumpets",
    "trumpet",
    2
   ],
   [
    "1 flute",
    "flute",
    1
   ],
   [
    "2 clarinets",
    "clarinet",
    2
   ],
   [
    "4 pairs of Vic Firth Drum sticks for marching band"
   ],
   [
    "Pearl Snare Drum Combination",
    "drum"
   ],
   [
    "Yamaha Keyboard and Stand",
    "keys"
   ],
   [
    "Pearl Marching Band Drum set Black",
    "drum"
   ],
   [
    "2 Pearl Marching Band Snare sets White",
    "drum"
   ]
  ],
  "thumb": "photos/small/castle-rock-top.jpg"
 },
 {
  "name": "Tonasket",
  "slug": "tonasket",
  "school": "Tonasket Middle and High School",
  "leader": "Mr. Eric Stiles",
  "side": "left",
  "x": 599,
  "y": 77,
  "got": [
   [
    "1 saxophone",
    "sax",
    1
   ],
   [
    "2 flutes",
    "flute",
    2
   ],
   [
    "2 trumpets",
    "trumpet",
    2
   ],
   [
    "2 cornets"
   ],
   [
    "2 clarinets",
    "clarinet",
    2
   ],
   [
    "8 recorders"
   ],
   [
    "1 ukulele"
   ],
   [
    "2 tuners/metronomes"
   ],
   [
    "2 music stands"
   ],
   [
    "1 drum set",
    "drum"
   ],
   [
    "several music books, percussion mallets, and pencils"
   ]
  ],
  "thumb": "photos/small/tonasket-top.jpg"
 },
 {
  "name": "Republic",
  "slug": "republic",
  "school": "Republic School District (K-12)",
  "leader": "Sara Cromwell",
  "side": "right",
  "x": 674,
  "y": 86,
  "got": [
   [
    "2 snare drum sets (w/ stands)",
    "drum"
   ],
   [
    "1 xylophone"
   ],
   [
    "12 new hand drums (various sizes)",
    "drum"
   ],
   [
    "1 flute",
    "flute",
    1
   ],
   [
    "1 clarinet",
    "clarinet",
    1
   ],
   [
    "1 bass recorder"
   ],
   [
    "1 sopranino recorder"
   ],
   [
    "1 soprano recorder"
   ],
   [
    "1 garklein recorder"
   ]
  ],
  "thumb": "photos/small/republic-top.jpg"
 },
 {
  "name": "Union Gap",
  "slug": "union-gap",
  "school": "Union Gap School",
  "leader": "Ms. Linda Doria",
  "side": "right",
  "x": 488,
  "y": 417,
  "got": [
   [
    "1 saxophone",
    "sax",
    1
   ],
   [
    "1 baritone horn"
   ],
   [
    "8 flutes",
    "flute",
    8
   ],
   [
    "8 clarinets",
    "clarinet",
    8
   ],
   [
    "6 music stands"
   ],
   [
    "drum set",
    "drum"
   ]
  ],
  "thumb": "photos/small/union-gap-top.jpg"
 },
 {
  "name": "Prosser",
  "slug": "prosser",
  "school": "Prosser Middle and High School",
  "leader": "Mr. Dan Norris",
  "side": "right",
  "x": 563,
  "y": 473,
  "got": [
   [
    "1 piccolo"
   ],
   [
    "5 flutes",
    "flute",
    5
   ],
   [
    "2 saxophones",
    "sax",
    2
   ],
   [
    "2 trombones",
    "trombone",
    2
   ],
   [
    "1 euphonium"
   ],
   [
    "6 music stands"
   ]
  ],
  "thumb": "photos/small/prosser-top.jpg"
 }
];
