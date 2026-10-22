"""Episode 5: Third Generation and Beyond. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 5,
    'title': 'Third Generation and Beyond',
    'span': (2000, 2025),
    'runtime': '10 min',
    'logline': ('Act 1, 2000–2010: the consoles become collectibles and the company changes shape. Act 2, 2010 '
     "onward: metering, the PODs, openGear cards, and the consoles' afterlives with their owners, "
     'ending with WILMA.'),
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
            'PHOTOS/Drawings/2012 - Wilma.png',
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
            'Modules/METER/M436L/19xx - M436L - WILMA - M436L.jpg',
        ),
    ],
    'beats': [
        (
            'Cold open: a used-price list',
            ('Around 2005 an old Ward-Beck web page listed what the cards were worth on the used market. An '
             'M460 input was $250, an M406M compressor $250, an M405 meter $200. A logic card was five '
             'dollars, less than shipping it. The consoles had been stripped for modules and the modules were '
             "being sold one at a time. That's where the third generation starts."),
            [
                ('Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - IMG_4064.jpg', 'M460A, $250 used in 2005'),
                (
                    'Modules/METER/M405/1975 - M405 - wbsps - module - m405 test meter.jpg',
                    'M405, $200 used in 2005',
                ),
            ],
        ),
        (
            "Act 1, 2000–2010: the consoles' second lives",
            ('The archive has very few company documents from the 2000s. The material that survives is mostly '
             "about the consoles once they'd left their first owners. Mark's in 2001. Richard's, and Glenn "
             "Fricker's at Spectre Sound, in 2003. A fluidaudio M460 in 2004. Desks built for news and network "
             'TV ended up in recording studios, rewired and still working.'),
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
            ('[ARCHIVIST: the archive has almost no dated Ward-Beck documents between 2000 and 2012. Record '
             'what you know here: ownership, location, the move from consoles to rack products, the people who '
             'carried the 8200 series and PODs through. Use an interview clip if you have one.]'),
            [
                (
                    'Modules/AMPLIFIERS/M8200/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
                    '8200 series, continued into the 2000s',
                ),
            ],
        ),
        (
            'Act 2, 2010 onward: metering',
            ('When the product line returns in the archive, most of it is metering. The AMS monitoring systems '
             'in 2013, then the 32ME, a 32-channel meter in one rack unit, along with the XTM4 and MP4 in '
             '2014. Then the MLC8 loudness and level meter in 2017, with its A, B, C and D versions. Since '
             '1975, when the M405 was a portable VU meter in a carry case, Ward-Beck had always built ways to '
             'see the audio.'),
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
            ("In 1994 a small new product appears: the POD. PODs are compact boxes, 'low cost audio problem "
             "solvers' in the ad copy, each doing one job well. POD7 in 1994, PODs 1, 4, 5, 8 and 9 in 1995, "
             'PODs 2 and 6 in 1997. The next generation of the company comes out of this line.'),
            [
                ('Products/PODS/POD7/1994 - POD7 - Front.jpg', 'POD7'),
                ('Products/PODS/POD6/1997 - POD6 - Front.jpg', 'POD6'),
            ],
        ),
        (
            'The PODs grow up',
            ("In 2014 the POD line gets redesigned, PODs 10 through 30, and POD33 follows in 2017. They're "
             'still small boxes that each fix one problem.'),
            [
                ('Products/PODS/POD22/2014 - POD22 - pod22_front.jpg', 'POD22'),
            ],
        ),
        (
            'Cards again: openGear and the 8200 D-series',
            ('In 2015 the modular idea comes back in a new form: openGear cards for audio and video '
             'distribution, conversion and Dolby decoding, plus D8200-series distribution amplifiers and the '
             "M8245A in MF8212 frames. It's still a frame full of cards, same as the MF6 in 1972."),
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
            ('This episode ends with one console. WILMA is an L3262, a split L-series desk built as a news '
             'console in Florida. In 2012 it was re-homed in Toronto, rewired and redrawn. In 2014 it was '
             'rebuilt with 32 M470R inputs, M462 EQs, M466 compressors and 16 custom M436L monitor modules, '
             'and it recorded Sarah Harmer, Whitehorse, Great Lake Swimmers, The Sadies and Buck 65. In 2025 a '
             "custom meter bridge carried the M436L on: 'the last WBS ever'. Ward-Beck was always about "
             "clients who couldn't find what they needed in a catalogue. The people keeping these consoles "
             'running now are those clients too.'),
            [
                ('PHOTOS/Drawings/2012 - Wilma.png', 'Project WILMA, 2012'),
                ('Modules/METER/M436L/19xx - M436L - WILMA - M436L.jpg', 'WILMA with M436L modules'),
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
        'narration': ('Before a feed goes to air, someone has to know how loud it is. The M405C extended range V U '
         'meter was a rack-mounted instrument for measuring lines across a wide range, from minus fifty to '
         'plus thirty decibels in two decibel steps. Signals come in on matching or bridging jacks and '
         'pass through an input transformer to a precision step attenuator. Field effect transistors form '
         'a high impedance preamplifier, which keeps tracking error low even when the line is loaded. An '
         'output amplifier follows. A switch can insert a sixty hertz notch filter at least thirty '
         'decibels deep, to cut out mains hum. The meter is fed through a source resistor that gives it '
         'the correct ballistic behaviour, zener diodes protect it from overload, and a second output '
         'feeds a headset jack. Operators got a standard, trustworthy reading of any line, and they could '
         'listen to it too.'),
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
        'narration': ('By the twenty-tens, one cable could carry dozens of audio channels, far more than anyone could '
         'listen to at once. The 32ME-MADI is a one rack unit confidence monitor for a MADI stream. It '
         'shows thirty-two channels at once on tri-colored bar graph meters, each with a peak dot riding '
         'above its level bar, and it can switch between channels one to thirty-two and thirty-three to '
         'sixty-four. Sixteen error lights mark any stereo pair that has no audio data. The input arrives '
         'on coaxial cable or fiber and leaves again through a low latency loop-through, while the audio '
         'is also broken out as sixteen A E S pairs. Turn the knob, and any pair can be heard on '
         'headphones or the analog monitor outputs. Radio Magazine gave it a Pick Hit award. Engineers '
         'could see a whole stream at a glance, without interrupting it.'),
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
        'narration': ('In a surround sound control room, the old radio idea of muting comes back, spread across eight '
         'speakers. The MLC8A multi-channel level control displays and mixes a five point one plus stereo '
         'set of digital signals, fed on balanced or unbalanced A E S inputs. Eight bar graph meters show '
         'the incoming levels. Eight rotary controls set each feed: left, right, centre, low frequency '
         'effects, the two surrounds, and a stereo pair. Each knob is also a push-push switch that mutes '
         'its signal instantly. Its ring of lights goes dark except for one flashing light, so the mute is '
         'easy to see. A master control sets the level of the whole mix, and pushing it mutes all eight '
         'channels. Two mixes can be stored as presets, a stereo mode switches between full surround and '
         'stereo-only listening, and an optional remote panel mirrors the controls. Mute and tally carried '
         'over into surround monitoring.'),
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
        'narration': ('Every digital plant needs a common clock, and a known tone to line up against. The POD33, one of '
         "Ward-Beck's compact PODs, is a digital audio reference signal generator. It can lock to external "
         'video, to an external A E S reference, or to its own internal forty-eight or ninety-six '
         'kilohertz clock. Lights on the front panel show which reference is in use. If one flashes, that '
         'reference is missing, and the POD works down a set order to find the next one available. Four '
         'independent outputs, each balanced or unbalanced, can be set to carry an A E S reference or word '
         "clock. Each output's tone can be one hundred, four hundred, or one thousand hertz, at any level "
         'from full scale down to minus sixty decibels, or digital silence. PODs mount one at a time or in '
         'pairs. It is a small box that keeps everything downstream in step.'),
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
        'narration': ("In the openGear era, Ward-Beck's circuits became cards that share one frame. The D6201B is a "
         'dual A E S distribution amplifier card. It takes incoming digital audio and makes four copies of '
         'each signal, or, in another mode, up to eight outputs that are sample rate converted. Cable '
         'equalization and reclocking let it recover signals reliably. Without equalization it handles '
         'coaxial runs of up to six hundred metres, and for longer runs an equalizer switch can be pressed '
         'in. Lights on the card edge show lock, no lock, and equalizer status, and the card can be '
         'monitored or set up remotely with DashBoard software. With the high density rear module, twenty '
         'cards fit in a two rack unit frame. One feed comes in, and many clean feeds go out wherever the '
         'plant needs them.'),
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
