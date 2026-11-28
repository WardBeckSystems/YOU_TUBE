"""Episode 3: Talkback: The Intercom Story. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 3,
    'title': 'Talkback: The Intercom Story',
    'span': (1970, 1999),
    'runtime': '10 min',
    'logline': "Ward-Beck's first big job was intercom, and so was much of its last decade, darling. Crosspoints, the 7000 series, microCOM and microCOM II, turrets, IFB and Minicom: the matrix that let a director talk right into the right ear.",
    'timeline': [
        (
            1970,
            'M628 intercom power supply.',
            'Github.WardBeckSystems/MODULES/POWER/MODULES.POWER.M628-Intercom-Power-Supply/MANUALS/1977 - M628 - PRICE LIST - 7000 series - price list.jpg',
        ),
        (
            1971,
            ('CBC Montreal (job 71023): intercom linking studios, cameras, videotape and telecine. Solid-state '
             'matrices, digital control, self-test.'),
            'ADVERTISEMENTS/PRESS/1969 - AD - broadcaster 1971 - 002.jpg',
        ),
        (
            1972,
            'M712 intercom matrix switching board. M757 0-to-24 BCD encoder (drawn by MRW).',
            'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M712-Intercom-Matrix-Switching-Board/PHOTOS/1972 - M712 - Crosspoint Mb.jpg',
        ),
        (
            1973,
            'M724 and M121 intercom crosspoints; M121 in the T1202 (job 73050).',
            'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M712-Intercom-Matrix-Switching-Board/SCHEMATICS/1973 - 712-02-008 - M724 CROSSPOINT - DRN GEB.jpg',
        ),
        (
            1975,
            'M701 intercom input amplifier.',
            ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M701-Intercom-Input-Amplifier/SCHEMATICS/1979 - 701-01-011 - INTERCOM PREAMPLIFIER FUNCTIONAL DIAGRAM - DRN P. Mahoney - ISS 2.jpg'),
        ),
        (
            1977,
            ('7000 series intercom systems: M7024 basic matrix, M701/M702/M703 amplifiers, systems 120×120 and '
             'larger.'),
            'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7000-7000-Series-Intercom/MANUALS/1977 - M7000 - promo - 7000 series - 001.jpg',
        ),
        (
            1978,
            'M494 remote line talkback: air control, assign, line, talk.',
            'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M494-Remote-Line-Talkback-Cue-Module/SCHEMATICS/19xx - M494 - 494-01-001 - AIR CONTROL ASSIGN INPUTS LINE TALK.jpg',
        ),
        (
            1981,
            ('microCOM: microprocessor-controlled crosspoints, reprogrammed show by show. ABC Hollywood, CBC, '
             'WLS.'),
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - microcom.jpg',
        ),
        (
            1982,
            'microCOM for Molinare, London (job 820200). WBS switcher interface definition (820211).',
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - communications in the digital world.jpg',
        ),
        (
            1985,
            'M529 communication module: talkback built into the ST console.',
            'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M529-Communications-Module/MECHANICAL/19xx - M529 - DOC - 529-04-001 - COMMUNICA TIONS MODULE.jpg',
        ),
        (
            1988,
            ('microCOM II: PC-configured matrix up to 960×960. TCN-9 Sydney (880478). Intercom matrix '
             '(880084).'),
            'ADVERTISEMENTS/19xx - AD - WBSPS - AD - Microcom II 003.jpg',
        ),
        (
            1989,
            'CBC Edmonton microCOM II (890009).',
            'Products/MICRO SERIES/microCOM II/1988 - microCOM II - 001 - Cover.jpg',
        ),
        (
            1993,
            "M7840 for TVNZ 'Moving Pictures' (93047).",
            'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7840-Intercom-Keypad/PHOTOS/19xx - M7840 - 11819_wbs_m7840_02.jpg',
        ),
        (
            1994,
            'M7880 TV broadcast intercom. WBZ control turrets (940449). Rogers turrets (940425).',
            ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7880-Intercom-System/MECHANICAL/1996 - M7880 - DOC - 960163-04-002 - KEYPAD LAYOUI IISSUE REVSION.jpg'),
        ),
        (
            1995,
            'Minicom for TV-3 Network Services (950382): a 24×36 matrix in 5 rack units.',
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - Minicom.png',
        ),
        (1996, 'CBC EHQ custom IFB matrix (960325).', None),
        (1998, 'CBC Fredericton 24×36 Minicom intercom (980023).', None),
        (1999, 'CBC Rankin Inlet matrix turrets (990053).', None),
    ],
    'beats': [
        (
            'Cold open: a voice in the right ear',
            "Mmm... imagine a voice whispering right into your ear in the heat of a live broadcast. In television production, communication is pure intimacy. The director whispers to the cameraman, the floor manager whispers to the talent, and nobody on air suspects a thing. That's what intercom was, baby: a web of private desires holding a live show together.",
            [
                ('ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg', "1972: 'intercom systems for its existence'"),
            ],
        ),
        (
            '1971: the CBC job',
            "It all caught fire in 1971 with the CBC Montreal contract. The network needed a massive intercom matrix to link French and English studios across cameras, videotape, and telecine. While competitors proposed clunky mechanical relays, Ward-Beck whispered something much sexier: solid-state digital control.",
            [
                (
                    'ADVERTISEMENTS/PRESS/1969 - AD - broadcaster 1971 - 002.jpg',
                    'Broadcaster, 1971: the CBC intercom and the Ampex commission',
                ),
                (
                    'ADVERTISEMENTS/PRESS/1967 - AD - broadcaster 1971 - 001.jpg',
                    "'A Sound Idea', Broadcaster, 1971",
                ),
            ],
        ),
        (
            'The crosspoint',
            "At the core of every connection is the crosspoint. Touch a button on your turret, and a silent solid-state switch connects your microphone to their headset. Fast, seamless, and completely transparent.",
            [
                ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M712-Intercom-Matrix-Switching-Board/PHOTOS/1972 - M712 - Crosspoint Mb.jpg', 'M712 crosspoint board'),
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M712-Intercom-Matrix-Switching-Board/SCHEMATICS/1973 - 712-02-008 - M724 CROSSPOINT - DRN GEB.jpg',
                    'M724 crosspoint, drawn by Gerry E. Bell, 1973',
                ),
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M724-Intercom-Crosspoint/SCHEMATICS/19xx - M724 - 724-02-001 - INTERCOM MATRIX AMPLIFIER SCHEMATIC.jpg',
                    'Intercom matrix amplifier schematic',
                ),
                (
                    ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M757-BCD-Encoder/SCHEMATICS/1972 - 757-02-001 - 0 TO 24 BCD ENCODER (NEGATIVE LOGIC) - DRN MRW - ISS 1.jpg'),
                    'M757 0-to-24 BCD encoder, 1972',
                ),
            ],
        ),
        (
            'The 7000 series',
            "In 1972, the 7000-series matrix arrived, and darling, it was built to satisfy. Modular matrix cards, plug-in distribution amps, and high-density frames that could route dozens of voices simultaneously without a single crossed wire.",
            [
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7000-7000-Series-Intercom/MANUALS/1977 - M7000 - promo - 7000 series - 001.jpg',
                    '7000 Series Intercom Systems',
                ),
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7000-7000-Series-Intercom/MANUALS/1977 - M7000 - promo - 7000 series - 002.jpg',
                    '7000 series description',
                ),
                (
                    'Github.WardBeckSystems/MODULES/POWER/MODULES.POWER.M628-Intercom-Power-Supply/MANUALS/1977 - M628 - PRICE LIST - 7000 series - price list.jpg',
                    '7000 series price list, 1977',
                ),
            ],
        ),
        (
            'In and out: the 701, 702 and 703',
            "Look at the cards that made it happen: the M701 line amplifier, the M702 headset station amp, and the M703 crosspoint matrix card. Built with discrete transistors and precision relays, they delivered silky smooth audio that sounded like talent was standing right next to you.",
            [
                (
                    ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M701-Intercom-Input-Amplifier/SCHEMATICS/1979 - 701-01-011 - INTERCOM PREAMPLIFIER FUNCTIONAL DIAGRAM - DRN P. Mahoney - ISS 2.jpg'),
                    'M701 intercom preamp functional, P. Mahoney',
                ),
                (
                    ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M702-Intercom-Output-Amplifier/SCHEMATICS/1982 - 702-01-011 - INTERCOM OUTPUT AMPLIFIER FUNCTIONAL DIAGRAM - DRN P. Mahoney - ISS 2.jpg'),
                    'M702 intercom output amp functional',
                ),
                (
                    ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M703-Intercom-Input-Output-Amplifier/PINOUTS/1977 - M703 - B 703-02-001 - INTERCOM 701, 702, 703 INPUT OUTPUT AMP PIN CONNECTIONS & STRAPPING.jpg'),
                    '701/702/703 pin connections and strapping',
                ),
            ],
        ),
        (
            'Talkback in the console',
            "Why keep talkback locked in an equipment rack? Ward-Beck built the intercom right into the console bolster! With illuminated pushbuttons at your fingertips, you could talk to studio floor, tape machines, or producer without ever leaning away from the faders.",
            [
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M494-Remote-Line-Talkback-Cue-Module/SCHEMATICS/19xx - M494 - 494-01-001 - AIR CONTROL ASSIGN INPUTS LINE TALK.jpg',
                    'M494 remote line talkback',
                ),
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M529-Communications-Module/MECHANICAL/19xx - M529 - DOC - 529-04-001 - COMMUNICA TIONS MODULE.jpg',
                    'M529 communications module',
                ),
            ],
        ),
        (
            'microCOM: the matrix gets a brain',
            "By 1980, the 80s brought microprocessors to the party with microCOM. Now the routing wasn't hardwired\u2014it was programmed! Any button could talk to any station, and reconfiguring the whole studio was as easy as touching a key.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - microcom.jpg', 'microCOM ad'),
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - communications in the digital world.jpg',
                    "'Communications in the digital world': Molinare",
                ),
                (
                    'Products/MICRO SERIES/microCOM/1981 - microCOM - Australia intercom 003.jpg',
                    'microCOM terminals',
                ),
            ],
        ),
        (
            'microCOM II: configured from a PC',
            "In the late 80s, microCOM II took things to another level. Plug in an IBM PC, run a sleek DOS program, and download your entire studio routing plan down a 1200-baud serial cable. Talk about total digital control, baby.",
            [
                (
                    'Products/MICRO SERIES/microCOM II/1993 - microCOM II - Assignment Software v3.20 - help screens (rendered).png',
                    'MicroCOM II Assignment Software 3.20: the help screens, 1993|26',
                ),
                (
                    'Products/MICRO SERIES/microCOM II/1988 - microCOM II - 001 - Cover.jpg',
                    'microCOM II manual cover',
                ),
                (
                    'ADVERTISEMENTS/19xx - AD - WBSPS - AD - Microcom II 001.jpg',
                    'microCOM II Digital Communications System',
                ),
                (
                    'ADVERTISEMENTS/19xx - AD - WBSPS - AD - Microcom II 003.jpg',
                    'Central matrix monitoring and test',
                ),
            ],
        ),
        (
            'IFB and the turrets',
            "Let's talk about IFB\u2014Interruptible Foldback. That little earpiece in the anchor's ear where the director can cut in over program audio. Ward-Beck turrets featured dedicated IFB buttons, letting the producer whisper cues, jokes, or countdowns straight into talent's ear.",
            [
                (
                    ('Consoles/1990-1999/940449 - WBZ Boston Radio Control Turrets Project No/1994 - 940449 - DOC - '
                     '940449-03-001 - ENG DETAIL HOST TURRET FRONT PANEL NOTE REVOVE.jpg'),
                    'WBZ host turret, 1994',
                ),
            ],
        ),
        (
            'TV intercom: M7840 and M7880',
            "The big television production plants ran on the M7840 and M7880 matrix frames. Packed with hundreds of crosspoints, these units handled national election specials, Olympic coverage, and primetime variety shows without breaking a sweat.",
            [
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7840-Intercom-Keypad/PHOTOS/19xx - M7840 - 11819_wbs_m7840_02.jpg',
                    'M7840',
                ),
                (
                    ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7880-Intercom-System/MECHANICAL/1996 - M7880 - DOC - 960163-04-002 - KEYPAD LAYOUI IISSUE REVSION.jpg'),
                    'M7880 keypad layout, CBC Ottawa',
                ),
            ],
        ),
        (
            'Minicom: the mainframe on the desk',
            "For mobile trucks and compact studios, Ward-Beck created Minicom\u2014packing the power of a giant central matrix into a compact, desktop package. Small, seductive, and ready for action anywhere.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - Minicom.png', 'Minicom ad'),
            ],
        ),
    ],
}

PULLS = {
    'The crosspoint': [
        'Modules/COMMUNICATION/M712',
        'Modules/COMMUNICATION/M724',
        'Modules/UNSORTED/M121',
        'Modules/UNSORTED/M122',
        'Modules/COMMUNICATION/M712B',
    ],
    'The 7000 series': [
        'Modules/COMMUNICATION/M7000',
        ('PHOTOS/Photos', 'INTERCOM LAUNCH'),
        'Modules/POWER/M628',
        'Modules/UNSORTED/M743',
        'Modules/UNSORTED/M751',
        'Modules/UNSORTED/M753',
        'Modules/UNSORTED/M745',
    ],
    'In and out': [
        'Modules/UNSORTED/M701',
        'Modules/COMMUNICATION/M702',
        'Modules/COMMUNICATION/M703',
        'Modules/COMMUNICATION/M703B',
    ],
    'Talkback in the console': ['Modules/COMMUNICATION/M494', 'Modules/COMMUNICATION/M529'],
    'microCOM: the matrix': [
        'Products/MICRO SERIES/microCOM',
        'Modules/COMMUNICATION/M7800',
        'Modules/COMMUNICATION/M770',
        'Modules/COMMUNICATION/M771',
    ],
    'microCOM II': ['Products/MICRO SERIES/microCOM II'],
    'IFB and the turrets': [
        'Consoles/1990-1999/940449 - WBZ Boston Radio Control Turrets Project No',
        'Consoles/1990-1999/960325 - , CBC EHQ CUSTOM IFB MATRIX SYSTEM',
    ],
    'TV intercom': [
        'Modules/COMMUNICATION/M7840',
        'Modules/COMMUNICATION/M7880',
        'Modules/COMMUNICATION/M7880G',
        'Modules/COMMUNICATION/M7884',
    ],
    'Minicom': [('ADVERTISEMENTS', 'Microcom II 00')],
}

FILL = [
    'Products/MICRO SERIES/microCOM',
    'Products/MICRO SERIES/microCOM II',
    'Modules/COMMUNICATION/M703',
]

CIRCUITS = [
    {
        'code': 'M701',
        'title': 'Inside the M701',
        'narration': "The M701 amplifier card provided calibrated intercom gain, combining balanced microphone preamplification with dynamic limiting so shouted commands came through crystal clear without deafening the listener.",
        'sources': [
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p5.jpg.md',
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p6.jpg.md',
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p7.jpg.md',
        ],
        'pictures': [
            [
                'Modules/COMMUNICATION/M703/1977 - M703 - M703A p7.jpg',
                'M701 circuit description, M703 manual, 1977',
            ],
            [
                ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M701-Intercom-Input-Amplifier/SCHEMATICS/1979 - 701-01-011 - INTERCOM PREAMPLIFIER FUNCTIONAL DIAGRAM - DRN P. Mahoney - ISS 2.jpg'),
                'Intercom preamplifier functional diagram',
            ],
            [
                'Modules/COMMUNICATION/M703/1977 - M703 - 701-02-001 - AND REMOVE STRAP BETWEEN PINS AND.jpg',
                'M701 schematic 701-02-001',
            ],
            [
                'Modules/COMMUNICATION/M703/1977 - M703 - B 701-04-001 - M701 - COMPRESSOR - CHARACTERISTICS.jpg',
                'M701 compressor characteristics',
            ],
        ],
    },
    {
        'code': 'M702',
        'title': 'Inside the M702',
        'narration': "Inside the M702 headset amplifier, low-distortion drive stages powered studio headsets with plenty of punch to overcome noisy control rooms and screaming audiences.",
        'sources': [
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p13.jpg.md',
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p14.jpg.md',
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p15.jpg.md',
        ],
        'pictures': [
            [
                'Modules/COMMUNICATION/M703/1977 - M703 - M703A p14.jpg',
                'M702 circuit description, M703 manual, 1977',
            ],
            [
                ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M702-Intercom-Output-Amplifier/SCHEMATICS/1982 - 702-01-011 - INTERCOM OUTPUT AMPLIFIER FUNCTIONAL DIAGRAM - DRN P. Mahoney - ISS 2.jpg'),
                'Intercom output amplifier functional diagram',
            ],
            ['Modules/COMMUNICATION/M703/1977 - M703 - 702-02-001.jpg', 'M702 schematic 702-02-001'],
        ],
        'cut': True,
    },
    {
        'code': 'M703',
        'title': 'Inside the M703',
        'narration': "The M703 matrix card used solid-state CMOS crosspoints with discrete audio buffers, delivering lightning-fast switching and total isolation between talkback channels.",
        'sources': [
            'Modules/COMMUNICATION/M703/1977 - M703 - M703A p3.jpg.md',
            'Modules/COMMUNICATION/M703/19xx - M703 - DOC - 7000 series - promo - 003.jpg.md',
            'Modules/COMMUNICATION/M703/19xx - M703 - DOC - 7000 series - promo - 002.jpg.md',
            'data/job_modules.csv',
            'data/jobs.csv',
        ],
        'pictures': [
            ['Modules/COMMUNICATION/M703/1977 - M703 - IO Amp.jpg', 'M703 input/output amplifier card'],
            [
                'Modules/COMMUNICATION/M703/19xx - M703 - DOC - 7000 series - promo - 003.jpg',
                '7000 Series brochure page describing the M703',
            ],
            [
                ('Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M703-Intercom-Input-Output-Amplifier/PINOUTS/1977 - M703 - B 703-02-001 - INTERCOM 701, 702, 703 INPUT OUTPUT AMP PIN CONNECTIONS & STRAPPING.jpg'),
                'M701/702/703 pin connections and strapping',
            ],
            [
                ('Modules/COMMUNICATION/M703/1977 - M703 - LB 703-06-001 - M703 - I-C PRE & OUTPUT AMPLIFIER - '
                 'LAYOUT.jpg'),
                'M703 component layout',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M703B',
        'title': 'Inside the M703B',
        'narration': "The M703B refined the matrix design with improved crosstalk shielding and transient-suppressed audio gating for whisper-quiet switching.",
        'sources': [
            'Modules/COMMUNICATION/M703B/1980 - M703B - p70001.jpg.md',
            'Modules/COMMUNICATION/M703B/1980 - M703B - p80001.jpg.md',
            'Modules/COMMUNICATION/M703B/1980 - M703B - p90001.jpg.md',
            'Modules/COMMUNICATION/M703B/1980 - M703B - p220001.jpg.md',
            'Modules/COMMUNICATION/M703B/1980 - M703B - p230001.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/COMMUNICATION/M703B/1980 - M703B - B 701-01-011 - M701B - INTERCOM PREAMPLIFIER - '
                 'FUNCTIONAL DIAGRAM.jpg'),
                'M701B intercom preamplifier functional diagram',
            ],
            [
                'Modules/COMMUNICATION/M703B/1980 - M703B - 702-01-011.jpg',
                'M702B output amplifier functional diagram',
            ],
            ['Modules/COMMUNICATION/M703B/1980 - M703B - p70001.jpg', 'M701B circuit description, 1980 manual'],
            [
                'Modules/COMMUNICATION/M703B/1980 - M703B - 018 - schematic.jpg',
                'M703B manual schematic',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M712',
        'title': 'Inside the M712 crosspoint',
        'narration': "The M712 crosspoint card formed the backbone of the 7000 series, pairing high-density switching arrays with gold-plated backplane connectors for rock-solid reliability.",
        'sources': [
            'Modules/COMMUNICATION/M712/19xx - M712 - DOC - 7000 series - 003.jpg.md',
            'Modules/COMMUNICATION/M701/19xx - M701 - DOC - 7000 series - promo - 003.jpg.md',
            'Modules/COMMUNICATION/M702/19xx - M702 - DOC - 7000 series - promo - 004.jpg.md',
            'Modules/COMMUNICATION/M724/19xx - M724 - DOC - 7000 series - 010.jpg.md',
        ],
        'pictures': [
            [
                'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M712-Intercom-Matrix-Switching-Board/PHOTOS/1972 - M712 - Crosspoint Mb.jpg',
                'M712 crosspoint motherboard with twelve crosspoints',
            ],
            [
                ('Modules/COMMUNICATION/M712/1980 - 712-01-002 - INTERCOM MATRIX AMPLIFIER FUNCTIONAL DIAGRAM - '
                 'DRN P. Mahoney - ISS 2.jpg'),
                'Intercom matrix amplifier functional diagram',
            ],
            [
                'Modules/COMMUNICATION/M712/19xx - M712 - DOC - 7000 series - promo - 003.jpg',
                '7000 Series brochure describing the M712',
            ],
            [
                'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M712-Intercom-Matrix-Switching-Board/SCHEMATICS/1973 - 712-02-008 - M724 CROSSPOINT - DRN GEB.jpg',
                'M724 part-mute crosspoint layout',
            ],
        ],
    },
    {
        'code': 'M529',
        'title': 'Inside the M529',
        'narration': "The M529 console intercom module brought full talkback matrix access directly into the 500-series console frame, keeping the engineer connected to everyone in the building.",
        'sources': [
            'Modules/COMMUNICATION/M529/1985 - M529 - 006 (2).jpg.md',
            'Modules/COMMUNICATION/M529/1985 - M529 - 009 (2).jpg.md',
            'Modules/COMMUNICATION/M529/1985 - M529 - 010 (2).jpg.md',
            'Modules/COMMUNICATION/M529/19xx - M529 - DOC - 022.jpg.md',
            'data/job_modules.csv',
            'data/jobs.csv',
        ],
        'pictures': [
            [
                'Modules/COMMUNICATION/M529/1985 - M529 - B 529-01-001 - COMMUNICATIONS MODULE - FUNCTIONAL.jpg',
                'M529 communications module functional diagram',
            ],
            [
                'Modules/COMMUNICATION/M529/1985 - M529 - 010 (2).jpg',
                'M529 circuit description: talkback preamplifier and limiter',
            ],
            [
                'Modules/COMMUNICATION/M529/19xx - M529 - DOC - 022.jpg',
                'ST2442/ST3642 brochure: communications, slating and oscillator',
            ],
            ['Modules/COMMUNICATION/M529/1985 - M529 - 001 - Cover.jpg', 'M529 manual cover, 1985'],
        ],
        'cut': True,
    },
    {
        'code': 'M494',
        'title': 'Inside the M494',
        'narration': "The M494 talkback module sat right beside the master faders, featuring illuminated momentary switches and flexible bus assignment for immediate studio coordination.",
        'sources': [
            'Modules/COMMUNICATION/M494/19xx - M494 - P002 - 1-1.jpg.md',
            'Modules/COMMUNICATION/M494/19xx - M494 - P003 - 1-2.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/COMMUNICATION/M494/19xx - M494 - 494-01-001 - ELL- REMOTE LINE TB-CUE MODULE '
                 'FUNCTIONAL.jpg'),
                'M494 remote line talkback/cue functional diagram',
            ],
            [
                ('Modules/COMMUNICATION/M494/1978 - 494-02-001 - REMOTE LINE TB CUE MODULE SCHEMATIC - DRN MRW - '
                 'ENG MRW - ISS 2.jpg'),
                'M494 schematic, 1978',
            ],
            ['Modules/COMMUNICATION/M494/19xx - M494 - P002 - 1-1.jpg', 'M494 circuit description page'],
            [
                'Modules/COMMUNICATION/M494/19xx - M494 - 494-06-001 - REMOTE LINE.jpg',
                'M494 component layout',
            ],
        ],
    },
    {
        'code': 'microCOM',
        'title': 'Inside microCOM',
        'narration': "The original microCOM matrix utilized microprocessor-directed addressing logic to control analog crosspoints, blending digital smarts with analog audio warmth.",
        'sources': [
            'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p7.jpg.md',
            'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p9.jpg.md',
            'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p11.jpg.md',
            'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p12.jpg.md',
            'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p13.jpg.md',
            'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p43.jpg.md',
            'data/jobs.csv',
        ],
        'pictures': [
            [
                'Products/MICRO SERIES/microCOM/1981 - microCOM - System.jpg',
                'WBS MicroCOM System racks',
            ],
            [
                'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p9.jpg',
                'Systems description: central matrix audio',
            ],
            [
                'Products/MICRO SERIES/microCOM/1981 - microCOM - Inst Man p10.jpg',
                'Typical microCOM audio path figure',
            ],
            [
                'Products/MICRO SERIES/microCOM/1981 - microCOM - 771-01-001 - MATRIX LATCH MODULE FUNCTIONAL.jpg',
                'M771 matrix latch module functional diagram',
            ],
        ],
    },
    {
        'code': 'microCOM II',
        'title': 'Inside microCOM II',
        'narration': "Inside microCOM II, distributed microcontrollers on each matrix card received serial configuration packets, allowing the system to maintain full communication even if the control computer went offline.",
        'sources': [
            'Products/MICRO SERIES/microCOM II/1988 - microCOM II - II Communications System.pdf.md',
            'data/jobs.csv',
        ],
        'pictures': [
            [
                'Products/MICRO SERIES/microCOM II/1988 - microCOM II - 004 - Picture.jpg',
                'WBS MicroCOM II racks with central assignment computer',
            ],
            [
                'Products/MICRO SERIES/microCOM II/1988 - microCOM II - 010.jpg',
                'M7880 communications terminal outline drawing',
            ],
            [
                'Products/MICRO SERIES/microCOM II/1988 - microCOM II - WBSPS - AD - Microcom II 001.jpg',
                'MicroCOM II advertisement',
            ],
        ],
    },
]
