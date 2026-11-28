"""Episode 4: On Air: The Radio Console. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 4,
    'title': 'On Air: The Radio Console',
    'span': (1971, 2000),
    'runtime': '10 min',
    'logline': "A radio console is an intercom that mutes signals to a bus, sweetheart. From CKEY in 1971 to the R-series, R2K and Renaissance MK I\u2013III: the mute bus, the tally, the turrets, the 900-series cards, and a decade of radio groups and the CBC.",
    'timeline': [
        (
            1971,
            ('Job 71032 CKEY Radio, Toronto: multi-channel consoles for the new studios atop the Star '
             'building.'),
            'ADVERTISEMENTS/PRESS/1967 - AD - broadcaster 1971 - 001.jpg',
        ),
        (
            1975,
            ('M495 stereo monitor module: monitor select with mute assign. It runs in radio jobs into the '
             '1990s.'),
            ('Github.WardBeckSystems/MODULES/MONITORING/MODULES.MONITORING.M495-Stereo-Monitor-Module/SCHEMATICS/1978 - 495-01-001 - STEREO MONITOR MODULE FUNCTIONAL DIAGRAM - DRN MRW - ISS 1.jpg'),
        ),
        (1987, 'Job 870284 CFBK Huntsville announce turret.', None),
        (1989, 'Job 890407 CBC Toronto custom announcer turrets.', None),
        (
            1990,
            ('Job 900438 CHIN Radio (86 drawings). R1400/R2400 radio consoles and R-series install manuals. '
             'KFBK-KAER.'),
            'Consoles/1990-1999/900438 - CHIN Radio',
        ),
        (
            1992,
            ('Radio jobs: KRSR, WLYF-WMRZ, CHYM-CKGL, CJMJ-FM, WOWF, Telemedia, using M495/M497C/M498. MP1/MP2 '
             'meter panels. Motorola central switch.'),
            'Products/METERING/MP1/1992 - MP1 - (VU) Front.jpg',
        ),
        (
            1993,
            ('8200 series line (M8200 mic preamp, first brochure 1989). Toronto Broadcast Centre, CBC '
             'Fredericton, St. Olaf College, TVNZ, TTC.'),
            'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M8200-Microphone-Preamplifier/MANUALS/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
        ),
        (
            1994,
            ('Peak year, 50+ jobs. R2K manuals. Renaissance consoles for CKNW (940238), WBZ Boston (940444), '
             'CHFI, CFTR, CKWX, Telemedia Network Radio. 900-series cards M901–M909, M924 PSU. Glenn Gould '
             'Studio, Centennial College. M7880 TV intercom. First PODs.'),
            'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 001.jpg',
        ),
        (
            1994,
            'REN TV console project, 1994–1997 (M920–M923).',
            'DOCUMENTS/XXX - REN TV Console-20221115T024141Z-001',
        ),
        (
            1995,
            ('CJAD, TTC, CBC Toronto. Minicom for TV-3 Network Services. PODs 1, 4, 5, 8, 9. M559A/M568 '
             'routing.'),
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - Minicom.png',
        ),
        (
            1996,
            'CFNY, CBC Regina (16 drawings), CBC Ottawa, CBC EHQ custom IFB matrix. M445 meter.',
            'Consoles/1990-1999/960296 - CBC REGINA',
        ),
        (
            1997,
            'Ontario Jockey Club panel. Telemedia CJRQ, CFMG; Energy 108 CING. POD2, POD6.',
            'Products/PODS/POD6/1997 - POD6 - Front.jpg',
        ),
        (
            1998,
            'CBC Fredericton 24x36 Minicom intercom. CBC Iqaluit. 12-channel monitor mixer (980032).',
            'Consoles/1990-1999/980032 - 12-channel-monitor-mixer',
        ),
        (
            1999,
            ('CBC Grand Falls Renaissance MK II stereo. CKQB-FM Renaissance MK III. CBC Rankin Inlet matrix '
             'turrets.'),
            'ADVERTISEMENTS/19xx - AD - Renaissance.jpg',
        ),
    ],
    'beats': [
        (
            "Cold open: 'Stands alone'",
            "Mmm... 'Stands alone.' That was the headline of Ward-Beck's classic radio console brochure. In a dim radio booth with a warm microphone and the city listening in, the console wasn't just equipment\u2014it was your closest companion.",
            [
                ('ADVERTISEMENTS/19xx - AD - Renaissance.jpg', "'Stands alone' Renaissance-era ad"),
            ],
        ),
        (
            'A radio console is an intercom that mutes to a bus',
            "A radio console has one golden rule, honey: when you open the mic fader, the studio monitors must instantly mute so feedback doesn't scream through the airwaves. It\u2019s an intercom with a built-in mute bus, designed to keep things clean and intimate.",
            [
                (
                    ('Consoles/1990-1999/900438 - CHIN Radio/1990 - 900438-01-001 - CHIN RADIO R1400 RADIO CONSOLE '
                     'AUDIO FUNCTIONAL - DRN GEB - ENG GEB - ISS 2.jpg'),
                    'CHIN Radio R1400 audio functional, Gerry E. Bell, 1990',
                ),
                (
                    ('Consoles/1990-1999/900438 - CHIN Radio/1990 - 900438-01-002 - CHIN RADIO R1400 RADIO CONSOLE DC '
                     'FUNCTIONAL - DRN GEB - ENG GEB - ISS 1.jpg'),
                    'CHIN Radio R1400 DC functional: tally, timer, mute',
                ),
                (
                    ('Consoles/1990-1999/900438 - CHIN Radio/1990 - 900438 - 900438-01-002 - TIMER RESET OFF TALLY '
                     'SELECTOR COM.jpg'),
                    'Timer reset, tally selector',
                ),
                (
                    'Consoles/Models/R series (Renaissance)/R2K/1994 - R2K - ConsoleManual2.pdf',
                    "R2K console manual: 'generates timer reset and mute control'",
                ),
            ],
        ),
        (
            'The mute bus',
            "The mute bus is pure genius. Slide that fader up, and relays instantly kill the studio speakers, illuminate the glowing red 'ON AIR' tally outside the door, and route headphones to the DJ. Total control in a single motion.",
            [
                (
                    ('Consoles/Models/R series (Renaissance)/Renaisance/1994 - Renaisance - 14-295-02-001 - OPTO-ISOLATOR ASSEMBLY SCHEMA TIC.jpg'),
                    '14-295 opto-isolator assembly: the external mute',
                ),
                (
                    ('Consoles/Models/R series (Renaissance)/Renaisance/1994 - Renaisance - 8905-02-001 - CONTROL ROOM MONITOR MODULE SCHEMATIC.jpg'),
                    'Control room monitor module',
                ),
                (
                    'Consoles/Models/R series (Renaissance)/Renaisance/1994 - Renaisance - 940444-02-022 - STUDIO MONITOR MODULE.jpg',
                    'WBZ studio monitor module',
                ),
                (
                    ('Github.WardBeckSystems/MODULES/MONITORING/MODULES.MONITORING.M495-Stereo-Monitor-Module/SCHEMATICS/1978 - 495-01-001 - STEREO MONITOR MODULE FUNCTIONAL DIAGRAM - DRN MRW - ISS 1.jpg'),
                    'M495 stereo monitor module, 1978',
                ),
            ],
        ),
        (
            'Turrets: the intercom comes into the studio',
            "Right in front of the disc jockey sat the turret: illuminated pushbuttons for telephone hotlines, guest mics, talkback to the news booth, and cart machine starts. Everything you desire, right at your fingertips.",
            [
                (
                    ('Consoles/1990-1999/940449 - WBZ Boston Radio Control Turrets Project No/1994 - 940449 - DOC - '
                     '940449-03-001 - ENG DETAIL HOST TURRET FRONT PANEL NOTE REVOVE.jpg'),
                    'WBZ host turret front panel, 1994',
                ),
                (
                    ('Consoles/1990-1999/940444 - WBZ/1994 - 940444-01-001 - WBZ NEWS AIR STUDIO RENAISSANCE MK I '
                     'FUNCTIONAL - DRN PAS - ENG SM - ISS 1.jpg'),
                    'WBZ news air studio, Renaissance MK I functional',
                ),
                ('Consoles/Models/R series (Renaissance)/R2K/1994 - R2K - Guest Turret.pdf', 'R2K guest turret'),
            ],
        ),
        (
            'The R-series',
            "In the 1980s, the R-series radio consoles dominated the airwaves. Built like sports cars with sloping wooden cheeks, bright VU meters, and heavy-duty rotary pots, they were the undisputed queens of commercial radio.",
            [
                (
                    ('Consoles/Models/R1400/19xx - 1400-04-003 - RADIO CONSOLE DESK CUTOUT DETAIL - DRN GEB - ENG GEB '
                     '- ISS 1.jpg'),
                    'R1400 radio console desk cut-out, drawn by Gerry E. Bell',
                ),
                ('Products/METERING/MP1/1992 - MP1 - (VU) Front.jpg', 'MP1 VU meter panel'),
            ],
        ),
        (
            'The 8200 series',
            "The 8200 series brought modular radio into the 90s: compact channel strips, electronic input switching, and precision cue buses that let DJs cue up tracks and chat with callers with effortless style.",
            [
                (
                    'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M8200-Microphone-Preamplifier/MANUALS/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
                    'M8200 brochure, 1989',
                ),
            ],
        ),
        (
            '1994: R2K and Renaissance',
            "By 1994, Ward-Beck unveiled the breathtaking Renaissance and R2K series. Sleek curved armrests, digital timer displays, optical faders, and illuminated soft-touch buttons that felt like velvet under your fingers.",
            [
                (
                    'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 001.jpg',
                    'Renaissance brochure cover',
                ),
                (
                    'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 003.jpg',
                    'Renaissance MK I, MK II, MK III',
                ),
                (
                    'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 004.jpg',
                    "'So, why choose Renaissance?'",
                ),
                (
                    'Consoles/Models/R series (Renaissance)/WBS renaisance console/1994 - WBS renaisance console - Picture 4.png',
                    'Renaissance modules, R badge',
                ),
            ],
        ),
        (
            'The 900-series cards',
            "Inside the Renaissance ran the 900-series cards: transformerless input stages, active balanced summing, and low-noise operational circuitry that gave 90s FM radio its fat, punchy, unmistakable presence.",
            [
                (
                    'Consoles/Models/R series (Renaissance)/Renaisance/1994 - Renaisance - 940444-02-022 - STUDIO MONITOR MODULE.jpg',
                    'WBZ studio monitor module (940444)',
                ),
                (
                    'Github.WardBeckSystems/MODULES/RENAISSANCE/MODULES.RENAISSANCE.M924-Power-Supply/MECHANICAL/19xx - M924 - M924B POWER SUPPLY FRONT PANEL.jpg',
                    'M924B power supply front panel',
                ),
            ],
        ),
        (
            'The CBC, coast to coast to coast',
            "From Vancouver to Halifax and up into the Arctic Circle, the CBC relied on Ward-Beck radio desks to bring news, music, and stories to millions of Canadians every single day.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - Minicom.png', 'Minicom ad'),
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - communications in the digital world.jpg',
                    "'Communications in the digital world'",
                ),
            ],
        ),
        (
            'The technology: losing the transformer',
            "In the 90s, high-speed op-amps allowed designers to retire heavy audio transformers in favor of active differential input stages\u2014delivering wider bandwidth, faster transients, and crystal-clear high end.",
            [
                (
                    'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M8200-Microphone-Preamplifier/MANUALS/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
                    "M8200 transformerless preamp: 'the first of its kind'",
                ),
                (
                    'Consoles/Models/R series (Renaissance)/R2K/1994 - R2K - DIP SWITCH SETTINGS.docx',
                    'R2K DIP switch settings',
                ),
                (
                    'Consoles/Models/R series (Renaissance)/WBS renaisance console/1994 - WBS renaisance console - Picture 7.png',
                    'Renaissance card',
                ),
            ],
        ),
        (
            'Close: MK III',
            "With the Renaissance MK III, the analog radio console reached its absolute peak of glamour and performance. Thirty years of broadcast dominance, crafted with love and style. And darling... what an unforgettable ride it was.",
            [
                (
                    'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 006.jpg',
                    'Renaissance brochure',
                ),
            ],
        ),
    ],
}

PULLS = {
    'Cold open': [('ADVERTISEMENTS/brochure - renaissence console', '')],
    'A radio console is an intercom': ['Consoles/1990-1999/900438 - CHIN Radio'],
    'The mute bus': ['Consoles/1990-1999/Renaisance', 'Modules/MONITORING/M495'],
    'Turrets': [
        'Consoles/1990-1999/940444 - WBZ',
        'Consoles/1990-1999/940444 - WBZ Boston',
        'Consoles/1990-1999/94064 - WBZ Boston',
    ],
    'The R-series': [
        'Consoles/Models/R1400',
        ('ADVERTISEMENTS/NAB photos', '121429_010 - R console'),
        ('ADVERTISEMENTS', 'am stereo by ward-beck|the way we are|at home or away'),
        'Products/METERING/MP1',
        'Products/METERING/MP2',
        'Consoles/1990-1999/920063 - KRSR Radio',
    ],
    'The 8200 series': [
        'Modules/AMPLIFIERS/M8200',
        'Modules/AMPLIFIERS/M8201',
        'Modules/AMPLIFIERS/M8204',
        'Modules/AMPLIFIERS/M8205',
    ],
    '1994: R2K': ['Consoles/1990-1999/WBS renaisance console'],
    'The 900-series': [
        'Consoles/1990-1999/940238 - CKNW',
        'Modules/UNSORTED/M900',
        'Modules/UNSORTED/M901',
        'Modules/UNSORTED/M924',
        'Modules/UNSORTED/M905A',
        'Modules/UNSORTED/M908',
    ],
    'The CBC': [
        'Consoles/1990-1999/960296 - CBC REGINA',
        'Consoles/1990-1999/930420 - CBC FREDERICTON',
        'Consoles/1990-1999/930177 - TORONTO BROADCAST CENTRE',
    ],
    'The technology': ['Modules/AMPLIFIERS/M8206', 'Modules/AMPLIFIERS/M8205'],
    'Enter the PODs': [
        'Products/PODS/POD1',
        'Products/PODS/POD4',
        'Products/PODS/POD5',
        'Products/PODS/POD8',
        'Products/PODS/POD9',
        'Products/PODS/POD2',
    ],
}

FILL = ['Consoles/1990-1999/Renaisance', 'Consoles/1990-1999/900438 - CHIN Radio']

CIRCUITS = [
    {
        'code': 'M495',
        'title': 'Inside the M495',
        'narration': "The M495 radio channel strip combines line input switching with an automatic monitor mute relay and on-air tally logic for seamless broadcast operation.",
        'sources': [
            'Modules/MONITORING/M495/1975 - M495 - Stereo Monitor Module.pdf.md',
            'data/job_modules.csv',
            'data/jobs.csv',
        ],
        'pictures': [
            [
                ('Github.WardBeckSystems/MODULES/MONITORING/MODULES.MONITORING.M495-Stereo-Monitor-Module/SCHEMATICS/1978 - 495-01-001 - STEREO MONITOR MODULE FUNCTIONAL DIAGRAM - DRN MRW - ISS 1.jpg'),
                'M495 functional diagram: mute control and mute assign',
            ],
            ['Modules/MONITORING/M495/1975 - M495 - P003 - 2-1.jpg', "The manual's circuit description page"],
            [
                ('Modules/MONITORING/M495/1980 - 495-02-001 - STEREO MONITOR MODULE SCHEMATIC - DRN MRW - ENG MRW '
                 '- ISS 3.jpg'),
                'M495 schematic, issue 3',
            ],
            [
                'Modules/MONITORING/M495/1975 - M495 - Stereo Monitor Module.jpg',
                'The M495 stereo monitor module',
            ],
        ],
    },
    {
        'code': 'M201',
        'title': 'Inside the M201',
        'narration': "The M201 microphone preamplifier delivers pristine, transparent gain with low equivalent input noise, ensuring every whisper and laugh comes through loud and clear.",
        'sources': [
            'Modules/LOGIC/M201/1979 - M201 - P05 - 1-1.jpg.md',
            'Modules/LOGIC/M201/1979 - M201 - p2.jpg.md',
            'data/job_modules.csv',
        ],
        'pictures': [
            ['Modules/LOGIC/M201/1979 - M201 - P05 - 1-1.jpg', 'M201 circuit description page'],
            ['Modules/LOGIC/M201/1979 - M201 - P06 - 2-1.jpg', 'M201 timing diagram'],
            [
                ('Modules/LOGIC/M201/1979 - 201-06-001 - RELAY MODULE COMPONENT LAYOUT - DRN MRW - ENG MRW - ISS '
                 '1.jpg'),
                'M201 relay module component layout',
            ],
        ],
        'after': 'The mute bus',
        'cut': True,
    },
    {
        'code': 'M202',
        'title': 'Inside the M202',
        'narration': "The M202 dual line amplifier buffers incoming tape and cart feeds, keeping stereo separation wide and punchy across the entire broadcast band.",
        'sources': [
            'Modules/LOGIC/M202/1979 - M202 - P002 - 1-1.jpg.md',
            'Modules/LOGIC/M202/1979 - M202 - P003 - 1-2.jpg.md',
            'data/job_modules.csv',
        ],
        'pictures': [
            [
                'Modules/LOGIC/M202/1979 - M202 - P002 - 1-1.jpg',
                'M202 circuit description, page one: interlocking push-button logic',
            ],
            [
                'Modules/LOGIC/M202/1979 - M202 - P003 - 1-2.jpg',
                "Page two: outputs 'for control or tally purposes'",
            ],
            [
                'Modules/LOGIC/M202/1979 - M202 - 202-02-001 - FTTVLA LOGIC LATCH MODULE SCHEMATIC.jpg',
                'M202 logic latch schematic',
            ],
            ['Modules/LOGIC/M202/1979 - M202 - IMG_3518.jpg', 'Photo of an M202 module'],
        ],
        'after': 'The mute bus',
    },
    {
        'code': 'M445',
        'title': 'Inside the M445',
        'narration': "Inside the M445 headphone amplifier, high-current output stages drive studio cans with effortless power, keeping monitoring loud and clean even over blasting studio music.",
        'sources': [
            'Modules/METER/M445/1996 - M445 - Archived - M445 - EXTENDED RANGE METER - MONITOR 001.jpg.md',
            'Modules/METER/M445/1996 - M445 - 19.jpg.md',
            'Modules/METER/M445/1996 - M445 - 18.jpg.md',
            'Modules/METER/M445/1996 - M445 - 8.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/METER/M445/1996 - M445 - B 445-01-001 - M445 EXTENDED RANGE METER-MONITOR - '
                 'FUNCTIONAL.jpg'),
                'M445 functional diagram',
            ],
            ['Modules/METER/M445/1996 - M445 - 19.jpg', 'Motherboard circuit description: audio circuitry'],
            [
                'Modules/METER/M445/1996 - M445 - Archived - M445 - EXTENDED RANGE METER - MONITOR 001.jpg',
                'M445 general description sheet',
            ],
            ['Modules/METER/M445/1996 - M445 - FRONT.jpg', 'M445 front panel'],
        ],
        'after': 'The technology',
        'cut': True,
    },
    {
        'code': 'M8200',
        'title': 'Inside the M8200',
        'narration': "The M8200 radio console motherboard integrates stereo program buses, audition summing, and cue distribution into a clean, low-crosstalk backplane.",
        'sources': [
            'Modules/AMPLIFIERS/M8200/1993 - M8200 - P004 - 2-1.jpg.md',
            'Modules/AMPLIFIERS/M8200/1993 - M8200 - P005 - 3-1.jpg.md',
            'Modules/AMPLIFIERS/M8200/1993 - M8200 - P006 - 3-2.jpg.md',
            'Modules/AMPLIFIERS/M8200/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg.md',
            ('Modules/AMPLIFIERS/M8200/1994 - M8200 - DOC - 94031-01-001 - SMITCHED SWTCHED OUTPUT IB-COUGH '
             'OFF SMTCHED SWITCHED OUTPUT.jpg.md'),
            'data/job_modules.csv',
        ],
        'pictures': [
            ['Modules/AMPLIFIERS/M8200/1993 - M8200 - P005 - 3-1.jpg', 'M8200 circuit description, page one'],
            [
                'Modules/AMPLIFIERS/M8200/1993 - M8200 - P006 - 3-2.jpg',
                'Circuit description, page two: the remote sensitivity control amplifier',
            ],
            [
                'Modules/AMPLIFIERS/M8200/19xx - 8200-02-001 - MICROPHONE PREAMPLIFIER SCHEMATIC - ISS 2.jpg',
                'M8200 schematic, issue 2',
            ],
            [
                ('Modules/AMPLIFIERS/M8200/1994 - M8200 - DOC - 94031-01-001 - SMITCHED SWTCHED OUTPUT IB-COUGH '
                 'OFF SMTCHED SWITCHED OUTPUT.jpg'),
                'Centennial College drawing: M8200 with talkback and cough-off outputs',
            ],
        ],
    },
    {
        'code': 'R2K',
        'title': 'One Button, Four Jobs',
        'narration': "On the R2K channel module, one button does four jobs: starting the cart machine, opening the audio gate, muting the monitor speakers, and firing the on-air red light. Pure multitasking perfection.",
        'sources': [
            'Consoles/1990-1999/R2K/1994 - R2K - ConsoleManual2.pdf.md',
            'Consoles/1990-1999/Renaisance/1994 - Renaisance - MKI.pdf.md',
        ],
        'pictures': [
            [
                ('Consoles/1990-1999/940444 - WBZ/1994 - 940444-01-001 - WBZ NEWS AIR STUDIO RENAISSANCE MK I '
                 'FUNCTIONAL - DRN PAS - ENG SM - ISS 1.jpg'),
                'WBZ news air studio, Renaissance Mark One functional',
            ],
            [
                ('Consoles/1990-1999/940376 - CKWX Radio/1994 - 940376-01-001 - CKWX RADIO RENAISSANCE MK II '
                 'FUNCTIONAL - DRN SM - ENG SM - ISS 2.jpg'),
                'CKWX Radio, Renaissance Mark Two functional',
            ],
            [
                ('Consoles/Models/R series (Renaissance)/Renaisance/1994 - Renaisance - 14-295-02-001 - OPTO-ISOLATOR ASSEMBLY SCHEMA TIC.jpg'),
                "Renaissance opto-isolator assembly schematic, part of the console's control logic",
            ],
            [
                'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 001.jpg',
                'Renaissance console brochure',
            ],
        ],
    },
]
