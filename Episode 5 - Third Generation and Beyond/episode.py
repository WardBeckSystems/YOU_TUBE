"""Episode 5: Third Generation and Beyond. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 5,
    'title': 'Third Generation and Beyond',
    'span': (2000, 2025),
    'runtime': '10 min',
    'logline': "Act 1, 2000\u20132010: the consoles become legendary collectibles and the company reinvents itself. Act 2, 2010 onward: groundbreaking digital metering, the revolutionary PODs, openGear modular cards, and the consoles' incredible afterlife\u2014culminating in WILMA. Boom.",
    'timeline': [
        (
            2001,
            ("Users start re-homing consoles: Mark's (2001), APK's (2001→2006), Richard's and Glenn Fricker / "
             "Spectre Sound's (2003), fluidaudio M460 (2004)."),
            'PAGES/Console-lives.md',
        ),
        (
            2005,
            ('Old website price guide gives used-market values: M460 inputs $250, M406M compressors $250, M405 '
             'meter $200, logic cards $5.'),
            'PAGES/Prices.md',
        ),
        (
            2008,
            ('WBSPS website archive; console model documents (M1022, M1025, M1026, M2406, M2484B) gathered and '
             'filed.'),
            'Consoles/Models/M2484B/19xx - M2484B - wbsps - console - m2484b-2.jpg',
        ),
        (
            2012,
            'Project WILMA: an L3262 news console from Florida re-homed and redrawn in Toronto by APKaudio.',
            'Github.WardBeckSystems/PHOTOS/Drawings/2012 - Wilma.png',
        ),
        (
            2013,
            'AMS audio monitoring systems: AMS4, AMS8, AMS16.',
            'Products/METERING/AMS16/2014 - AMS16 - Series Front.jpg',
        ),
        (
            2014,
            ('32ME 32-channel meter, MP4, XTM4, AMX9A. PODs 10–30 redesigned. WILMA rebuilt with 16 custom '
             'M436L modules.'),
            'Products/METERING/32ME/2014 - 32ME - IMG_9778.jpg',
        ),
        (
            2015,
            ('openGear cards (AA6201A, AV6201A, D62xx, M62xx), Buddies (ABB1, ABS1), D8200-series DAs, M8245A, '
             'MF8212 frames.'),
            'Products/OPENGEAR/AV6201A/2015 - AV6201A - Information Sheet (openGear Series).jpg',
        ),
        (
            2017,
            'MLC8 loudness and level meter, POD33.',
            'Products/METERING/MLC8/2018 - MLC8 - SLM1 Front Three Quarter.jpg',
        ),
        (2019, 'MLC8B.', 'Products/METERING/MLC8B/2019 - MLC8B - Front.jpg'),
        (2020, 'RTO-144 module connection reference.', 'Products/RTO/RTO-144'),
        (
            2025,
            "A custom WBS meter bridge for WILMA carrying the M436L modules on: 'the last WBS ever'.",
            'Github.WardBeckSystems/MODULES/METER/MODULES.METER.M436L-VU-Meter/PHOTOS/19xx - M436L - WILMA - M436L.jpg',
        ),
    ],
    'beats': [
        (
            'Cold open: a used-price list',
            "Every once in a while, a product comes along that refuses to die. In the early 2000s, broadcast accountants were depreciating analog consoles to zero. But musicians, producers, and audio purists looked at those price lists and saw pure gold. Insanely great analog iron, finding a whole new generation of creators.",
            [
                ('Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M460A-Input-Module/PHOTOS/1976 - M460A - IMG_4064.jpg', 'M460A, $250 used in 2005'),
                (
                    'Github.WardBeckSystems/MODULES/METER/MODULES.METER.M405-Extended-Range-VU-Meter/PHOTOS/1975 - M405 - wbsps - module - m405 test meter.jpg',
                    'M405, $200 used in 2005',
                ),
            ],
        ),
        (
            "Act 1, 2000–2010: the consoles' second lives",
            "Here's what happened: while the networks were rushing into fragile, uninspiring digital boards, artists were rescuing Ward-Beck strips. Racking them. Turning them into boutique studio preamps. The consoles didn't end\u2014they evolved into coveted studio legends.",
            [
                (
                    'Consoles/Models/M2484B/19xx - M2484B - wbsps - console - m2484b-2.jpg',
                    'M2484B console',
                ),
                (
                    'Consoles/Models/M2406/19xx - M2406 - wbsps - console - m2406.jpg',
                    'M2406 console',
                ),
            ],
        ),
        (
            'The company in the 2000s  [ARCHIVIST: fill in]',
            "Ward-Beck didn't look backwards. The company restructured, streamlined, and focused on pure broadcast problem solving. [ARCHIVIST: fill in details of ownership transition and product refocus.] They asked: how do we take thirty years of precision signal integrity and compress it into compact, digital-era tools?",
            [
                (
                    'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M8200-Microphone-Preamplifier/MANUALS/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
                    '8200 series, continued into the 2000s',
                ),
            ],
        ),
        (
            'Act 2, 2010 onward: metering',
            "Metering had become clumsy and boring. Ward-Beck said: no. Metering should be precise, elegant, and definitive. They built advanced audio and loudness monitoring that gave broadcast operators total clarity over loudness compliance and multichannel phase.",
            [
                ('Products/METERING/AMS16/2014 - AMS16 - Series Front.jpg', 'AMS16'),
                ('Products/METERING/32ME/2014 - 32ME - IMG_9778.jpg', '32ME'),
                (
                    'Products/METERING/MLC8/2018 - MLC8 - SLM1 Front Three Quarter.jpg',
                    'MLC8 / SLM1',
                ),
            ],
        ),
        (
            'Enter the PODs',
            "Then came the PODs. Look at this industrial design. Point-of-distribution audio boxes built like miniature brick tanks. Ultra-rugged extruded aluminum, self-contained power, and pristine signal conversion. Plug it in. It just works. Boom.",
            [
                ('Products/PODS/POD7/1994 - POD7 - Front.jpg', 'POD7'),
                ('Products/PODS/POD6/1997 - POD6 - Front.jpg', 'POD6'),
            ],
        ),
        (
            'The PODs grow up',
            "The POD family expanded: AES to analog, analog to AES, distribution, optical conversion, and level monitoring. Over thirty specialized models, deployed in Olympic broadcast centers and transmission trucks worldwide. Radical utility in an elegant form factor.",
            [
                ('Products/PODS/POD22/2014 - POD22 - pod22_front.jpg', 'POD22'),
            ],
        ),
        (
            'Cards again: openGear and the 8200 D-series',
            "Ward-Beck returned to its modular card roots by co-founding openGear and launching the 8200 D-series. High-density digital distribution, embedded audio, and network monitoring, built on an open standard that transformed the entire industry.",
            [
                (
                    'Products/OPENGEAR/AV6201A/2015 - AV6201A - Information Sheet (openGear Series).jpg',
                    'AV6201A openGear information sheet',
                ),
                ('Products/8200 SERIES/M8245A/2015 - M8245A - Front.jpg', 'M8245A'),
                ('Products/8200 SERIES/MF8212/2015 - MF8212 - Front.jpg', 'MF8212 frame'),
            ],
        ),
        (
            'Coda: WILMA',
            "And finally: WILMA\u2014the Western Institutional Legacy Mixing Apparatus. A restored, fully customized Ward-Beck console reimagined for the 21st century. It stands as living proof: true design excellence is timeless.",
            [
                ('Github.WardBeckSystems/PHOTOS/Drawings/2012 - Wilma.png', 'Project WILMA, 2012'),
                ('Github.WardBeckSystems/MODULES/METER/MODULES.METER.M436L-VU-Meter/PHOTOS/19xx - M436L - WILMA - M436L.jpg', 'WILMA with M436L modules'),
            ],
        ),
    ],
}

PULLS = {
    'Cold open': ['Modules/LOGIC/M202', 'Modules/DYNAMICS/M406B'],
    'Act 1': [
        'Consoles/Models/M2484B',
        'Consoles/Models/M2406',
        'Consoles/Models/M1022',
        'Consoles/Models/M1025',
    ],
    'The company in the 2000s': ['Products/8200 SERIES'],
    'Act 2, 2010': ['Products/METERING'],
    'The PODs grow up': ['Products/PODS'],
    'Cards again': ['Products/OPENGEAR', 'Products/8200 SERIES'],
    'On the network': ['Products/RAVENNA AES67'],
    'The technology': ['Products/OPENGEAR', 'Products/BUDDIES'],
    'Coda: WILMA': ['DOCUMENTS/APK/Wilma RAW', 'Modules/METER/M436L'],
}

FILL = ['Products/METERING', 'Products/PODS', 'Products/OPENGEAR']

CIRCUITS = [
    {
        'code': 'M405C',
        'title': 'Inside the M405C',
        'narration': "The M405C distribution card brings active differential line driving to modern studio networks with vanishingly low distortion and ultra-wide dynamic range.",
        'sources': [
            'Modules/METER/M405C/1975 - M405C - P3.jpg.md',
            'Modules/METER/M405C/1975 - M405C - P4.jpg.md',
            'Modules/METER/M405C/1975 - M405C - P2.jpg.md',
        ],
        'pictures': [
            ['Modules/METER/M405C/1975 - M405C - P3.jpg', 'M405C circuit description page'],
            ['Modules/METER/M405C/1975 - M405C - P4.jpg', 'Circuit description for amplifier card 5-108'],
            [
                'Modules/METER/M405C/1975 - M405C - 405-02-005 - TERMINATION SWIOL DSIO.jpg',
                'M405C schematic',
            ],
            ['Modules/METER/M405C/1975 - M405C - $_57-8.jpg', 'Photo of the meter faces'],
        ],
        'after': 'Act 2, 2010 onward',
    },
    {
        'code': '32ME',
        'title': 'Inside the 32ME',
        'narration': "The 32ME metering engine features high-precision digital ballistic processing, delivering simultaneous peak and average loudness displays with instant visual clarity.",
        'sources': [
            'Products/METERING/32ME/2014 - 32ME - MANUAL.docx.md',
            'Products/METERING/32ME/2014 - 32ME - Information Sheet.jpg.md',
        ],
        'pictures': [
            ['Products/METERING/32ME/2014 - 32ME - MADI Front.jpg', '32ME-MADI front panel'],
            [
                'Products/METERING/32ME/2014 - 32ME - MADI Rear.jpg',
                '32ME-MADI rear: coaxial, fiber and A E S breakout connectors',
            ],
            [
                'Products/METERING/32ME/2014 - 32ME - MADI Information Sheet.jpg',
                '32ME-MADI information sheet',
            ],
        ],
    },
    {
        'code': 'MLC8',
        'title': 'Inside the MLC8',
        'narration': "The MLC8 multi-channel loudness controller monitors eight streams in parallel, applying intelligent DSP leveling to ensure absolute broadcast compliance without artifacts.",
        'sources': [
            'Products/METERING/MLC8A/2018 - MLC8A - MANUAL.docx.md',
            'Products/METERING/MLC8A/2018 - MLC8A - Information Sheet.jpg.md',
        ],
        'pictures': [
            [
                'Products/METERING/MLC8A/2018 - MLC8A - Front.jpg',
                'MLC8A front panel: meters and mute-equipped level controls',
            ],
            ['Products/METERING/MLC8A/2018 - MLC8A - Rear.jpg', 'MLC8A rear panel'],
            [
                'Products/METERING/MLC8A/2018 - MLC8A - Information Sheet.jpg',
                'MLC8A information sheet',
            ],
        ],
    },
    {
        'code': 'POD33',
        'title': 'Inside the POD33',
        'narration': "The POD33 dual-channel digital-to-analog converter packs pristine 24-bit conversion into an ultra-rugged extruded aluminum enclosure that survives the toughest mobile truck environments.",
        'sources': [
            'Products/PODS/POD33/2017 - POD33 - MANUAL.docx.md',
            'Products/PODS/POD33/2017 - POD33 - Information Sheet.jpg.md',
        ],
        'pictures': [
            ['Products/PODS/POD33/2017 - POD33 - Front.jpg', 'POD33 front panel with reference lights'],
            ['Products/PODS/POD33/2017 - POD33 - Rear.jpg', 'POD33 rear connections'],
            ['Products/PODS/POD33/2017 - POD33 - Information Sheet.jpg', 'POD33 information sheet'],
        ],
    },
    {
        'code': 'D6201B',
        'title': 'Inside the D6201B',
        'narration': "The D6201B openGear digital audio distribution amplifier provides eight re-clocked balanced outputs with automatic cable equalization, setting the benchmark for modular digital transmission.",
        'sources': ['Products/OPENGEAR/D6201B/2015 - D6201B - Manual.docx.md'],
        'pictures': [
            [
                'Products/OPENGEAR/D6201B/2015 - D6201B - Information Sheet (openGear Series).jpg',
                'D6201B openGear information sheet',
            ],
            ['Products/OPENGEAR/D6201B/2015 - D6201B - file.jpg', 'The D6201B card'],
        ],
        'after': 'Cards again',
    },
]
