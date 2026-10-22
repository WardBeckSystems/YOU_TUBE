"""Episode 3: Talkback: The Intercom Story. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 3,
    'title': 'Talkback: The Intercom Story',
    'span': (1970, 1999),
    'runtime': '10 min',
    'logline': ("Ward-Beck's first big job was intercom, and so was much of its last decade. Crosspoints, the "
     '7000 series, microCOM and microCOM II, turrets, IFB and Minicom: the matrix that let a director '
     'talk into the right ear.'),
    'timeline': [
        (
            1970,
            'M628 intercom power supply.',
            'Modules/POWER/M628/1977 - M628 - PRICE LIST - 7000 series - price list.jpg',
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
            'Modules/COMMUNICATION/M712/1972 - M712 - Crosspoint Mb.jpg',
        ),
        (
            1973,
            'M724 and M121 intercom crosspoints; M121 in the T1202 (job 73050).',
            'Modules/COMMUNICATION/M712/1973 - 712-02-008 - M724 CROSSPOINT - DRN GEB.jpg',
        ),
        (
            1975,
            'M701 intercom input amplifier.',
            ('Modules/UNSORTED/M701/1979 - 701-01-011 - INTERCOM PREAMPLIFIER FUNCTIONAL DIAGRAM - DRN P. '
             'Mahoney - ISS 2.jpg'),
        ),
        (
            1977,
            ('7000 series intercom systems: M7024 basic matrix, M701/M702/M703 amplifiers, systems 120×120 and '
             'larger.'),
            'Modules/COMMUNICATION/M7000/1977 - M7000 - promo - 7000 series - 001.jpg',
        ),
        (
            1978,
            'M494 remote line talkback: air control, assign, line, talk.',
            'Modules/COMMUNICATION/M494/19xx - M494 - 494-01-001 - AIR CONTROL ASSIGN INPUTS LINE TALK.jpg',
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
            'Modules/COMMUNICATION/M529/19xx - M529 - DOC - 529-04-001 - COMMUNICA TIONS MODULE.jpg',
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
            'Modules/COMMUNICATION/M7840/19xx - M7840 - 11819_wbs_m7840_02.jpg',
        ),
        (
            1994,
            'M7880 TV broadcast intercom. WBZ control turrets (940449). Rogers turrets (940425).',
            ('Modules/COMMUNICATION/M7880/1996 - M7880 - DOC - 960163-04-002 - KEYPAD LAYOUI IISSUE '
             'REVSION.jpg'),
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
            ("A director says 'ready camera two', and only camera two hears it. An anchor hears the producer "
             "but the audience doesn't. That's intercom, and before Ward-Beck made famous consoles, intercom "
             'was how it paid the rent.'),
            [
                ('ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg', "1972: 'intercom systems for its existence'"),
            ],
        ),
        (
            '1971: the CBC job',
            ('The CBC was consolidating its French and English facilities in Quebec and needed intercom '
             "linking studios, cameras, videotape and telecine. Ward-Beck's bid was solid-state matrices with "
             'digital control, so only a few wires had to run between master control and the equipment room. '
             'Rodger Beck pointed out that it could test itself. Then Ampex asked whether the same switching '
             'could carry program audio: about 100 sources to any of 100 destinations.'),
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
            ('An intercom matrix is a grid of switches, and each switch is a crosspoint. The M712 is the '
             'matrix switching board, and the M724 and M121 are the crosspoints. The names come straight from '
             "the drawings: 'normally off', 'part mute', 'permanently on'. Even the M757 is in here, a 0-to-24 "
             'BCD encoder, because something has to tell the matrix which key was pressed.'),
            [
                ('Modules/COMMUNICATION/M712/1972 - M712 - Crosspoint Mb.jpg', 'M712 crosspoint board'),
                (
                    'Modules/COMMUNICATION/M712/1973 - 712-02-008 - M724 CROSSPOINT - DRN GEB.jpg',
                    'M724 crosspoint, drawn by Gerry E. Bell, 1973',
                ),
                (
                    'Modules/COMMUNICATION/M724/19xx - M724 - 724-02-001 - INTERCOM MATRIX AMPLIFIER SCHEMATIC.jpg',
                    'Intercom matrix amplifier schematic',
                ),
                (
                    ('Modules/UNSORTED/M757/1972 - 757-02-001 - 0 TO 24 BCD ENCODER (NEGATIVE LOGIC) - DRN MRW - ISS '
                     '1.jpg'),
                    'M757 0-to-24 BCD encoder, 1972',
                ),
            ],
        ),
        (
            'The 7000 series',
            ("By 1977 it's a catalogue line: the 7000 series. Two basic plug-ins do everything, an amplifier "
             'module and a crosspoint module. Each crosspoint card holds twelve crosspoints, switches without '
             'clicks at unity gain with 100 dB of isolation, and closes on a contact to ground. Systems could '
             'be 120 by 120 and larger, all in standard MF7 frames wired with telephone-type terminal blocks. '
             'The preamp would take a dynamic mic or a carbon telephone element, and the 3-watt amp had a '
             'solid-state mute.'),
            [
                (
                    'Modules/COMMUNICATION/M7000/1977 - M7000 - promo - 7000 series - 001.jpg',
                    '7000 Series Intercom Systems',
                ),
                (
                    'Modules/COMMUNICATION/M7000/1977 - M7000 - promo - 7000 series - 002.jpg',
                    '7000 series description',
                ),
                (
                    'Modules/POWER/M628/1977 - M628 - PRICE LIST - 7000 series - price list.jpg',
                    '7000 series price list, 1977',
                ),
            ],
        ),
        (
            'In and out: the 701, 702 and 703',
            ('Every station in the system needs a way in and a way out. The M701 is the input preamplifier, '
             'the M702 the output amplifier, and the M703 does both, with one drawing that shows how all three '
             'are strapped. In the archive the M703 has 139 files. It shows up everywhere, from the Glenn '
             'Gould Studio to job 920002.'),
            [
                (
                    ('Modules/UNSORTED/M701/1979 - 701-01-011 - INTERCOM PREAMPLIFIER FUNCTIONAL DIAGRAM - DRN P. '
                     'Mahoney - ISS 2.jpg'),
                    'M701 intercom preamp functional, P. Mahoney',
                ),
                (
                    ('Modules/COMMUNICATION/M702/1982 - 702-01-011 - INTERCOM OUTPUT AMPLIFIER FUNCTIONAL DIAGRAM - '
                     'DRN P. Mahoney - ISS 2.jpg'),
                    'M702 intercom output amp functional',
                ),
                (
                    ('Modules/COMMUNICATION/M703/1977 - M703 - B 703-02-001 - INTERCOM 701, 702, 703 INPUT OUTPUT AMP '
                     'PIN CONNECTIONS & STRAPPING.jpg'),
                    '701/702/703 pin connections and strapping',
                ),
            ],
        ),
        (
            'Talkback in the console',
            ('Intercom moved into the consoles too. The M494 remote line talkback module has controls for air, '
             'assign, line and talk. The M529 communication module put talkback inside the ST consoles of the '
             'eighties.'),
            [
                (
                    'Modules/COMMUNICATION/M494/19xx - M494 - 494-01-001 - AIR CONTROL ASSIGN INPUTS LINE TALK.jpg',
                    'M494 remote line talkback',
                ),
                (
                    'Modules/COMMUNICATION/M529/19xx - M529 - DOC - 529-04-001 - COMMUNICA TIONS MODULE.jpg',
                    'M529 communications module',
                ),
            ],
        ),
        (
            'microCOM: the matrix gets a brain',
            ('In 1981 the crosspoints get a microprocessor. MicroCOM gives every station access to every other '
             'station, and the crosspoint assignments can be reprogrammed show by show. The ad lists ABC '
             "Hollywood, the CBC, England and WLS. In London, Molinare's production complex had digital "
             "intercom terminals throughout, running Ward-Beck's custom software. Intercom: the only Ward-Beck "
             'product designed so people could argue more efficiently.'),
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
            ('MicroCOM II, 1988, is set up from a PC with matrix, terminal, group, block and IFB files written '
             'and then sent to the system. The central matrix is built from blocks of 24 inputs by 24 outputs '
             'and grows to 960 by 960, and you only install the crosspoints you actually use. It tests itself '
             'as well. An M7890 terminal injects tone and listens for it, an M777A watches every crosspoint on '
             'a bus, and an M7720 scans every power supply and sounds an alarm when one drifts. TCN-9 in '
             'Sydney and CBC Edmonton bought one. The program that set it up survives: MicroCOM II Assignment '
             'Software, version 3.20, copyright 1991 to 1993. Its help screens list the keys. F2 selects a terminal, '
             'F3 edits its attributes, and F9 transfers the data to the matrix.'),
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
            ("IFB is the mix-minus feed in the talent's ear: the whole program except their own voice, with "
             'the producer able to break in. Through the nineties the CBC kept ordering it: an EHQ custom IFB '
             'matrix in 1996, and matrix turrets for Rankin Inlet in 1999. Turrets are small panels of '
             'intercom keys for announcers, hosts and guests, and they bring us to radio.'),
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
            ("For television there's the M7840, built for TVNZ's 'Moving Pictures' in 1993, and the M7880 TV "
             'broadcast intercom in 1994, with keypads laid out for CBC Ottawa in 1996.'),
            [
                (
                    'Modules/COMMUNICATION/M7840/19xx - M7840 - 11819_wbs_m7840_02.jpg',
                    'M7840',
                ),
                (
                    ('Modules/COMMUNICATION/M7880/1996 - M7880 - DOC - 960163-04-002 - KEYPAD LAYOUI IISSUE '
                     'REVSION.jpg'),
                    'M7880 keypad layout, CBC Ottawa',
                ),
            ],
        ),
        (
            'Minicom: the mainframe on the desk',
            ("Minicom's ad copy: 'mainframe performance in a desktop-sized package'. A 24 by 36 matrix in five "
             'rack units. TV-3 Network Services bought one in 1995 and CBC Fredericton in 1998. Next: what '
             'happens when an intercom learns to mute. The radio console.'),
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
        'narration': ("In the Ward-Beck 7000 Series intercom, every station's voice starts at the M701 Intercom "
         "Preamplifier. It takes the microphone at a director's or crew member's position and lifts it to "
         'line level for the crosspoint matrix. Its input could be strapped for a one-hundred-fifty-ohm '
         'dynamic microphone, a carbon microphone, or both in parallel. The amplifier could even power one '
         'or two carbon microphones by itself. Inside, a field-effect transistor works as a variable '
         'resistance on the first amplifier stage. It is steered by a rectified sample of the output, '
         'which gives the circuit what the manual calls its compressor action, over a range of twenty-five '
         'decibels. A front-panel gain control then feeds a power stage with an actively balanced output '
         'of up to plus eighteen decibels above one milliwatt. Quiet speakers and loud ones both reached '
         'the matrix at a steady, usable level.'),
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
                ('Modules/UNSORTED/M701/1979 - 701-01-011 - INTERCOM PREAMPLIFIER FUNCTIONAL DIAGRAM - DRN P. '
                 'Mahoney - ISS 2.jpg'),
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
        'narration': ('At the listening end of every intercom path sits the M702 Intercom Output Amplifier. It takes a '
         'mixed bus from the crosspoint matrix and drives a station loudspeaker with up to three watts '
         'into eight ohms. Its input is an actively balanced, differential operational amplifier. A '
         'front-panel level control follows, and it could also be mounted up to twenty-five feet away. '
         'That control feeds a solid-state muting switch built on a field-effect transistor. Grounding one '
         'control pin mutes the audio, and grounding another overrides the mute. Two sensing transistors '
         'watch for a very low load or a short circuit and cut the drive to the power transistors before '
         'they can be destroyed. For the crew, that meant a loud, clear talkback speaker that could be '
         'silenced on command and would survive a shorted cable.'),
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
                ('Modules/COMMUNICATION/M702/1982 - 702-01-011 - INTERCOM OUTPUT AMPLIFIER FUNCTIONAL DIAGRAM - '
                 'DRN P. Mahoney - ISS 2.jpg'),
                'Intercom output amplifier functional diagram',
            ],
            ['Modules/COMMUNICATION/M703/1977 - M703 - 702-02-001.jpg', 'M702 schematic 702-02-001'],
        ],
        'cut': True,
    },
    {
        'code': 'M703',
        'title': 'Inside the M703',
        'narration': ('The M703 put both ends of an intercom station on one card. In the 7000 Series, a central rack of '
         'amplifiers and crosspoints served passive control stations out in the production areas. The M703 '
         'combined one low-level microphone preamplifier, the M701, with one three-watt power amplifier, '
         "the M702, on a single printed circuit card. So a station's outgoing microphone and its incoming "
         'speaker feed sat side by side. The 1977 manual describes each half in turn. First comes the '
         'carbon-or-dynamic microphone preamplifier with its field-effect transistor compressor. Then '
         'comes the speaker amplifier, with solid-state muting and short-circuit protection. Twelve M703 '
         "cards fit in one three-rack-unit frame. Ward-Beck's brochure names the payoff: efficient "
         "packaging, better rack density, and the logical association of each station's input and output. "
         'The archive links the M703 to work for Glenn Gould Studio in 1994.'),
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
                ('Modules/COMMUNICATION/M703/1977 - M703 - B 703-02-001 - INTERCOM 701, 702, 703 INPUT OUTPUT AMP '
                 'PIN CONNECTIONS & STRAPPING.jpg'),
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
        'narration': ('By 1980 the station card had become the M703B, built from the M701B preamplifier and the M702B '
         'output amplifier. The new preamplifier accepts a dynamic microphone, a carbon microphone or a '
         'line input. The choice can be made on the module or remotely from a key panel station, so '
         'operators could use headsets with either type of microphone. In carbon mode, a relay applies '
         'about twelve volts to power the microphone, and three or four can run in parallel. A limiter '
         'replaced the compressor. A field-effect transistor in a loss pad, controlled by a rectified '
         'voltage, holds a constant plus eight decibel output over a thirty decibel input range. Green and '
         'red lights show threshold and overload. The M702B added logic-controlled full mute, partial mute '
         'and override, and a balanced line output for up to six headsets. Crews got steady levels and a '
         'speaker that could be turned down instead of switched off.'),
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
        'narration': ('At the heart of the 7000 Series sat the crosspoint matrix, and its building block was the M712. '
         'Each card is a twelve-by-one balanced audio matrix: twelve station feeds in, and one mixed bus '
         "out to an output amplifier. Ward-Beck's brochure explains how it works. Dual operational "
         'amplifiers form a solid-state, balanced, transient-free switch. Each input bridges at thirty '
         'thousand ohms, so one source can feed many buses without being loaded down. When off, a '
         'crosspoint gives one hundred decibels of attenuation. A unity-gain summing amplifier delivers a '
         'balanced six-hundred-ohm output, and a direct input lets matrix groups be cascaded. Each '
         'crosspoint is switched by grounding a single control wire, and can be set to normally on, '
         'normally off, or a partial mute. The M724 was one of these variants, strapped for partial mute. '
         'Any station could reach any other, cleanly and without clicks.'),
        'sources': [
            'Modules/COMMUNICATION/M712/19xx - M712 - DOC - 7000 series - 003.jpg.md',
            'Modules/COMMUNICATION/M701/19xx - M701 - DOC - 7000 series - promo - 003.jpg.md',
            'Modules/COMMUNICATION/M702/19xx - M702 - DOC - 7000 series - promo - 004.jpg.md',
            'Modules/COMMUNICATION/M724/19xx - M724 - DOC - 7000 series - 010.jpg.md',
        ],
        'pictures': [
            [
                'Modules/COMMUNICATION/M712/1972 - M712 - Crosspoint Mb.jpg',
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
                'Modules/COMMUNICATION/M712/1973 - 712-02-008 - M724 CROSSPOINT - DRN GEB.jpg',
                'M724 part-mute crosspoint layout',
            ],
        ],
    },
    {
        'code': 'M529',
        'title': 'Inside the M529',
        'narration': ("In Ward-Beck's ST Series stereo television consoles, the intercom moved into the mixer itself. "
         'The M529 Communications Module provides talkback, cue feed and a test oscillator in one console '
         'strip. On the talkback side, a gooseneck microphone feeds an input transformer and a '
         'preamplifier with thirty decibels of sensitivity range. A field-effect transistor limiter holds '
         'the output constant, and a two-colour light glows green at limiting and red at overload. '
         'Pushbuttons send that voice to the four auxiliary outputs, monitors two to four and a spare. It '
         'can also slate voice or tone onto the master outputs. The three-watt cue amplifier mixes the '
         'prefade-listen bus with outside intercom inputs, switched by solid-state crosspoints, and feeds '
         'a balanced headset line and a speaker that can be muted. The operator could talk to the studio '
         "and hear the house intercom from the console. It appears on CFTO's ST console job of 1988."),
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
        'narration': ('For remote broadcasts, the M494 Remote Line Talkback and Cue Module connected the console to the '
         'outside world. It works with an M451 Talkback Module and an M453A Cue Amplifier, and handles up '
         'to eight two-way remote lines. Each line is picked with interlocked pushbuttons and terminated '
         'at a balanced, centre-tapped six hundred ohms. In listen mode, the selected line passes through '
         'relay contacts to the cue amplifier. In cue mode, console program or an off-air feed goes back '
         'down the line, and a green light shows it. In talkback mode, a relay connects the talkback '
         "amplifier to the line, lights a yellow lamp, and disables cue and listen. Once the line's "
         'channel is switched on at its M490 input module, an on-air lockout disables all of these and '
         'terminates the line, shown by a red light. The remote crew got cues and instructions, and a line '
         'on air was protected.'),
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
        'narration': ('With microCOM, Ward-Beck rebuilt the intercom around the microprocessor. The central matrix is '
         'made of blocks of twenty-four balanced inputs and twenty-four outputs. Each M724B matrix '
         'amplifier holds twenty-four solid-state crosspoints feeding one output, so any or all inputs can '
         'be mixed onto a bus. Buffer amplifiers isolate the incoming sources. A latch module refreshes '
         'small memory capacitors that hold each crosspoint on or off, sweeping all twenty-four buses '
         'about every one hundred fifty milliseconds. Controllers take key presses from the stations over '
         'a balanced serial data line, so each station needs only three pairs of wires: input, output and '
         'control. Any output controller can act as master, so one failure affects only its own group. '
         'After a power cut, the system tests itself and relearns its assignments from the terminals. The '
         'archive ties microCOM to the Molinare project and to NTC Hollywood.'),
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
        'narration': ('MicroCOM II, documented in 1988, brought the personal computer into the intercom. Its central '
         'matrix is still built from twenty-four by twenty-four blocks, which can be joined into matrices '
         'as large as nine hundred sixty by nine hundred sixty. All audio is actively balanced at plus '
         'eight decibels. Each M724B crosspoint module carries twenty-four balanced field-effect '
         'transistor switches, with more than one hundred decibels of cutoff. Microcontrollers refresh the '
         'crosspoint data about twenty times a second. A special frame gives each output bus its own '
         'program feed for interrupted foldback, so talent hears program until someone talks to them. '
         'Assignments are stored in erasable memory, so the system restarts in seconds. An IBM-type '
         'personal computer can reprogram any terminal from one central point. Stations could be '
         'reassigned without touching hardware. It went to TCN-9 Sydney and to CBC Edmonton.'),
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
