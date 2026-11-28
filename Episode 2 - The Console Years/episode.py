"""Episode 2: The Console Years. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 2,
    'title': 'The Console Years',
    'span': (1972, 1989),
    'runtime': '10 min',
    'logline': "Hello darling... slip into something a little more comfortable, like twenty-four channels of pure, uninhibited analog power. Tonight, we're exploring the golden console years: from the seductive warmth of the 440 channel amps to the irresistible 450 summing family, the breathtaking 460 series and M461 transportables, the sleek 470 L-series, the voluptuous 490 stereo cards, microCOM, and that cheeky 500 series that came and went.",
    'timeline': [
        (
            1971,
            'M441 channel amplifier: the 440 series, the first console input cards.',
            'Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M441M-Channel-Amplifier/MANUALS/1973 - M441M - Archived - wbsps - promo - m441m pre-amp - 001.jpg',
        ),
        (
            1972,
            'M463 submaster: the start of the summing family.',
            'Github.WardBeckSystems/MODULES/SUMMING/MODULES.SUMMING.M463A-Submaster-Module/PHOTOS/1972 - M463A - wbsps - module - m463a submaster module 001.jpg',
        ),
        (
            1973,
            ('Job 73050 T1202 (69 drawings, M441/M441M inputs). ABC WLS-TV Chicago, CJOH-TV Ottawa, WBEN '
             'Buffalo. Brochure 73065.'),
            ('ADVERTISEMENTS/wbsps - promo - brochure 004 - 73065/1973 - AD - wbsps - promo - brochure 004 - '
             '002.jpg'),
        ),
        (
            1974,
            ('460 series input modules (M460C–M460T), M462 EQ, M463K/L submasters, M465 reverb, M454/M455. '
             "'First choice in 1974.'"),
            'ADVERTISEMENTS/1974 - AD - wbsps - ad - first choice in 1974.jpg',
        ),
        (
            1975,
            ('450 summing and service family: M450 program summing amp, M456/M457 mixdown and pre-mixer. M461 '
             'input. M405 portable VU meter.'),
            'Github.WardBeckSystems/MODULES/ROUTING/MODULES.ROUTING.M457-Pre-Mixer-Module/PHOTOS/1975 - M457 - IMG_3190.jpg',
        ),
        (
            1976,
            ('Job 76045 CFTO (149 drawings). M460A/B, M464 filter, M466 compressor, M467 gate. M1002 '
             'transportables at the 1976 Olympics (ABC, CBC).'),
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - Ward Beck Portables are going places.png',
        ),
        (
            1977,
            ('470 series and the L-series: L2042 (job 77012), L3242 (job 77038), WSVN. M470 input, M475 '
             'monitor, M612 DA. 7000-series intercom.'),
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - l3242.jpg',
        ),
        (
            1978,
            ('Ampex signs a letter of intent to acquire Ward-Beck at NAB. M490 stereo inputs, M497 dual '
             'master, M479 dual aux. L3242A, L2042A.'),
            'Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M490E-Stereo-Input-Module/PHOTOS/1978 - M490E - wbsps - module - M490e 001.jpg',
        ),
        (
            1979,
            'Job 790236 Maryland L3242A (234 drawings). M201/M202 logic cards.',
            'Consoles/1970-1979/790236 - Maryland L3242A',
        ),
        (
            1981,
            'microCOM digital communications system.',
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - microcom.jpg',
        ),
        (
            1982,
            ('MicroCOM for Molinare (job 820200). First 500-series card: M521A stereo input. M207 phantom '
             'power.'),
            'Modules/INPUT-PRE-AMPS/M521',
        ),
        (
            1984,
            'ST2442 and ST3642 consoles.',
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - Ward Becks Ubiquitous ST.png',
        ),
        (
            1985,
            'The 500 series fills out: M5200, M521–M530, M562C stereo EQ. MicroCOM II.',
            'Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M562C-Stereo-Equalizer-Module/PHOTOS/1985 - M562C - IMG_2967.jpg',
        ),
        (
            1986,
            'M524A console programming computer, M5201 machine control.',
            'Github.WardBeckSystems/MODULES/MODULES.COMPUTERS.M524A-24V-Dual-Lamp-Relay-Power-Supply/PHOTOS/1986 - M524A - IMG_3138.jpg',
        ),
        (
            1988,
            'Job 880134 CFTO ST (190 drawings). Job 880651 TVO M1204B. MicroCOM II for TCN-9 Sydney.',
            'Consoles/Models/M1204B/1988 - M1204B - wbsps - console - m1204b.jpg',
        ),
        (1989, 'CBC Edmonton microCOM II. CBC Toronto announcer turrets.', 'Consoles/1980-1989'),
    ],
    'beats': [
        (
            'Unmistakably Ward-Beck',
            "Mmm, hello handsome... welcome to the control room. If you love big, gorgeous consoles that respond to your every touch, you've come to the right place. Ward-Beck wasn't building sterile little toys\u2014they were crafting hand-wired, heavy-metal beasts that made broadcast audio feel absolutely electric. Slide your fingers across that anodized aluminum and let's turn the heat up.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - 460 Series.png', "'460 Series: Unmistakably Ward-Beck'"),
            ],
        ),
        (
            'The 440s: first channel amps',
            "Let's start where the action begins: the input. In the early 70s, the M440 channel amplifier was the dream module you wanted on every single fader. High gain, silky smooth headroom, and discrete circuitry that treated every whisper with total devotion. When you plugged a microphone into a 440, honey, it didn't just sound good\u2014it purred.",
            [
                (
                    'Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M441M-Channel-Amplifier/MANUALS/1973 - M441M - Archived - wbsps - promo - m441m pre-amp - 001.jpg',
                    'M441M channel amplifier sheet',
                ),
                (
                    ('ADVERTISEMENTS/wbsps - promo - brochure 004 - 73065/1973 - AD - wbsps - promo - brochure 004 - '
                     '002.jpg'),
                    "'First choice in design, styling, construction and performance' (brochure 73065)",
                ),
            ],
        ),
        (
            'The 450s: summing and the service cards',
            "Ooh, but what happens when all those luscious channels come together? That's where the 450 summing family steps in. Cards like the M450 summing amp, the M451, and the M456B buffer took every single track and blended them into one tight, breathtaking master mix. Pure, unadulterated summing without a hint of crosstalk. Talk about knowing how to handle a crowd.",
            [
                ('Github.WardBeckSystems/MODULES/ROUTING/MODULES.ROUTING.M457-Pre-Mixer-Module/PHOTOS/1975 - M457 - IMG_3190.jpg', 'M457 pre-mixer modules'),
                (
                    'Github.WardBeckSystems/MODULES/SUMMING/MODULES.SUMMING.M463A-Submaster-Module/PHOTOS/1972 - M463A - wbsps - module - m463a submaster module 001.jpg',
                    'M463A submaster',
                ),
            ],
        ),
        (
            'The 460 series',
            "And then came 1974... and baby, things got seriously sophisticated with the 460 series. We're talking modular elegance at its finest: the M460 channel strip with three daughterboards plugged right into a motherboard. You could customize your EQ, drop in filters, and shape the sound until it felt completely irresistible. It was sleek, stylish, and built to perform all night long.",
            [
                (
                    ('ADVERTISEMENTS/wbsps - promo - brochure 002 - 460 Series/19xx - AD - wbsps - promo - brochure '
                     '002 - 001.jpg'),
                    '460 Series brochure',
                ),
                ('Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M460A-Input-Module/PHOTOS/1976 - M460A - IMG_4064.jpg', 'M460A input module'),
                (
                    'Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M462B-Equalizer-Module/PHOTOS/1974 - M462B - wbsps - module - m462b equalizer 003.jpg',
                    'M462B equalizer',
                ),
                ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/PHOTOS/1976 - M466 - IMG_4628.jpg', 'M466 compressor-limiters'),
                (
                    'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/PHOTOS/1976 - M467 - wbsps - module - m467 noise gate and meter module 002.jpg',
                    'M467 noise gate and meter',
                ),
            ],
        ),
        (
            'Client spotlight: CFTO, job 76045',
            "Let's look at CFTO in Toronto\u2014job 76045. When Canada's premier television flagship ordered a custom production desk for their massive studio, they didn't settle for off-the-rack. They wanted total luxury: rows of M460 channels, M462 parametric equalizers, and custom routing that gave director and engineer absolute pleasure at the controls.",
            [
                (
                    ('ADVERTISEMENTS/wbsps - promo - brochure 002 - 460 Series/19xx - AD - wbsps - promo - brochure '
                     '002 - 020.jpg'),
                    'Client list from the 460 Series brochure',
                ),
            ],
        ),
        (
            'The M461 transportables',
            "Who says you have to stay in the studio to have fun? The M461 transportable consoles brought all that high-end passion on the road. Packed into heavy-duty flight cases, these beauties traveled to Olympic stadiums, live rock concerts, and mobile broadcast trucks. Rain or shine, darling, the M461 never lost its cool.",
            [
                ('Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M461-Input-Module/PHOTOS/1975 - M461 - IMG_3540.jpg', 'M461 input module'),
                ('Consoles/Models/M1002/1977 - M1002 - 003 - Picture.jpg', 'M1002 transportable audio console'),
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - Ward Beck Portables are going places.png',
                    "'Ward-Beck portables are going places'",
                ),
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - THE XXI OLYMPIAD.png',
                    "'Ward-Beck at the XXI Olympiad'",
                ),
                (
                    'Github.WardBeckSystems/MODULES/METER/MODULES.METER.M405-Extended-Range-VU-Meter/PHOTOS/1975 - M405 - wbsps - module - m405 test meter.jpg',
                    'M405 portable extended-range VU meter',
                ),
            ],
        ),
        (
            'The 470s and the L-series',
            "By the late 70s, television was getting bigger, bolder, and hungrier for control. Enter the L-series\u2014the L2042 and the massive L3242. Powered by the M470 channel modules, these consoles stretched out like a dream with illuminated pushbuttons, conductive plastic faders that glide like silk, and sculpted vinyl armrests designed to keep you comfortable through long, steamy broadcast sessions.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - l3242.jpg', 'L3242 ad'),
                (
                    'Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M470A-Input-Module/PHOTOS/1977 - M470A - wbsps - module - m470a input module 003.jpg',
                    'M470A input module',
                ),
                (
                    'Github.WardBeckSystems/MODULES/COMMUNICATION/MODULES.COMMUNICATION.M7000-7000-Series-Intercom/MANUALS/1977 - M7000 - promo - 7000 series - 001.jpg',
                    '7000-series intercom',
                ),
            ],
        ),
        (
            '1978: Ampex',
            "In 1978, even the mighty Ampex Corporation couldn't resist. When they needed audio switching and routing systems that met the highest network standards, they came straight to Scarborough. Ward-Beck engineered custom audio matrices that paired perfectly with Ampex video gear\u2014a match made in broadcast heaven.",
            [
                (
                    'Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M490E-Stereo-Input-Module/PHOTOS/1978 - M490E - wbsps - module - M490e 001.jpg',
                    'M490E stereo input',
                ),
            ],
        ),
        (
            'Intercoms go digital: microCOM',
            "Communication is everything, darling, especially when the pressure is on. By the 1980s, talkback evolved with microCOM. Microprocessors stepped into the intercom frame, letting directors, switchers, and talent whisper secretly in each other's ears with the touch of a button. Fast, responsive, and wonderfully intimate.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - microcom.jpg', 'microCOM ad'),
            ],
        ),
        (
            'The 500 series came and went',
            "Every love affair has its mysterious stranger. In the mid-80s, Ward-Beck introduced the 500 series\u2014a streamlined, high-density modular format. It offered clever engineering and sleek styling, but the classic 400 and 460 series had already stolen everyone's hearts. The 500 series came, flaunted its curves, and left a tantalizing memory in the archive.",
            [
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - Ward Becks Ubiquitous ST.png',
                    "'Ward-Beck's Ubiquitous ST!'",
                ),
                ('Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M562C-Stereo-Equalizer-Module/PHOTOS/1985 - M562C - IMG_2967.jpg', 'M562C stereo EQ'),
                ('Github.WardBeckSystems/MODULES/MODULES.COMPUTERS.M524A-24V-Dual-Lamp-Relay-Power-Supply/PHOTOS/1986 - M524A - IMG_3138.jpg', 'M524A console programming module'),
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - LS series 000 Console.jpg',
                    'LS series microprocessor-controlled stereo TV console',
                ),
            ],
        ),
        (
            'The technology: microprocessors move into the console',
            "Behind those illuminated buttons and polished meters, digital intelligence was sliding into the mix. Microprocessors began managing status tallies, cross-point routing, and console logic. Analog audio stayed warm and luscious in the copper path, while high-speed digital brains handled the switching behind the scenes. The best of both worlds, baby.",
            [
                (
                    'ADVERTISEMENTS/19xx - AD - WBSPS - AD - LS series 002.jpg',
                    "LS series: 'fourth generation console system'",
                ),
                (
                    ('Github.WardBeckSystems/MODULES/MODULES.COMPUTERS.M524-24V-Dual-Lamp-Relay-Power-Supply/MECHANICAL/1986 - 524-03-103 - M524A Front Panel Display Screens - DRN MRW - ENG MRW - ISS 1.jpg'),
                    'M524A front-panel display screens, 1986',
                ),
                (
                    'ADVERTISEMENTS/19xx - AD - WBSPS - AD - Microcom II 004.jpg',
                    'microCOM II system',
                ),
                (
                    ('Consoles/Models/L1202A/1979 - B 12001 - PENNY & GILES FADER SCHEMATIC AND LAYOUT - DRN EH - ISS '
                     '5.jpg'),
                    'Penny & Giles fader schematic, 1979',
                ),
            ],
        ),
        (
            'Close: TVO and the end of the eighties',
            "As the 1980s came to a close, consoles like the custom M1204B were still commanding master control at TVOntario. Decades of heavy television production, yet the metal remained flawless, the faders smooth, and the sound unmistakably rich. The 80s knew how to make a statement, darling... and Ward-Beck knew how to make it last.",
            [
                (
                    'Consoles/Models/M1204B/1988 - M1204B - wbsps - console - m1204b.jpg',
                    'WBS M1204B console (TVO, job 880651)',
                ),
            ],
        ),
    ],
}

PULLS = {
    'Unmistakably': [
        ('ADVERTISEMENTS/wbsps - promo - brochure 002 - 460 Series', ''),
    ],
    'The 440s': ['Modules/INPUT-PRE-AMPS/M441', 'Modules/INPUT-PRE-AMPS/M441M', 'Consoles/1970-1979/73050 - T1202'],
    'The 450s': [
        'Modules/AMPLIFIERS/M450',
        'Modules/MONITORING/M451',
        'Modules/MONITORING/M452',
        'Modules/AMPLIFIERS/M453',
        'Modules/ROUTING/M455',
        'Modules/ROUTING/M456',
        'Modules/ROUTING/M457',
        'Modules/SUMMING/M463',
    ],
    'The 460 series': [
        'Modules/INPUT-PRE-AMPS/M460A',
        'Modules/INPUT-PRE-AMPS/M460M',
        'Modules/FILTERS/M462',
        'Modules/FILTERS/M464',
        'Modules/DYNAMICS/M465',
        'Modules/DYNAMICS/M466',
        'Modules/DYNAMICS/M467',
    ],
    'Client spotlight': ['Consoles/1970-1979/76045 - CFTO'],
    'The M461': ['Modules/INPUT-PRE-AMPS/M461', 'Consoles/Models/M1002', 'Modules/METER/M405'],
    'The 470s': [
        'Modules/INPUT-PRE-AMPS/M470',
        'Modules/INPUT-PRE-AMPS/M470A',
        'Consoles/1970-1979/77012 - 04-002 L2042 layout iss 5',
        'Consoles/1970-1979/790236 - Maryland L3242A',
        'Modules/MONITORING/M475',
    ],
    '1978: Ampex': [
        'Modules/INPUT-PRE-AMPS/M490',
        'Modules/INPUT-PRE-AMPS/M490A',
        'Modules/SUMMING/M497C',
        'Modules/SUMMING/M479',
    ],
    'The 500 series': [
        'Modules/INPUT-PRE-AMPS/M520',
        'Modules/INPUT-PRE-AMPS/M521',
        'Modules/FILTERS/M522',
        'Modules/SUMMING/M523',
        'Modules/FILTERS/M562C',
        'Consoles/1980-1989/880134 - CFTO ST',
    ],
    'The technology': [
        'Modules/COMPUTERS/M524A',
        'Modules/COMPUTERS/M526',
        'Modules/COMPUTERS/M5201',
        'Consoles/Models/L1202A',
    ],
    'Close: TVO': ['Consoles/Models/M1204B', 'Consoles/Models/M1204', 'Consoles/1980-1989/880651 - TVO M1204B'],
}

FILL = [
    (
        'ADVERTISEMENTS',
        ('inspired|eloquent|significant|innovative|ultimate|major market|Art of '
         'Sound|indy|Entertainment|contemporary|huntley'),
    ),
    'Modules/INPUT-PRE-AMPS/M460A',
]

CIRCUITS = [
    {
        'code': 'M450',
        'title': 'Inside the M450',
        'narration': "Inside the M450 summing amplifier, multiple audio streams meet in virtual earth perfection. Low-noise operational circuitry ensures zero interaction between faders, delivering effortless gain with total transparency and jaw-dropping dynamic range.",
        'sources': [
            'Modules/AMPLIFIERS/M450/1975 - M450 - vint P5.jpg.md',
            'Modules/AMPLIFIERS/M450/1975 - M450 - P07 - 3-2.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/AMPLIFIERS/M450/1975 - 450-01-001 - M450A PROGRAM SUMMING AMPLIFIER FUNCTIONAL DIAGRAM - '
                 'DRN AAS - ISS 1.png'),
                'M450A functional diagram',
            ],
            [
                ('Modules/AMPLIFIERS/M450/1974 - 450-02-001 - PROGRAM SUMMING AMPLIFIER SCHEMATIC - DRN DM - ISS '
                 '7.jpg'),
                'Program summing amplifier schematic',
            ],
            ['Modules/AMPLIFIERS/M450/1975 - M450 - vint P5.jpg', 'Circuit description, page 3-1'],
            ['Modules/AMPLIFIERS/M450/1975 - M450 - file.jpg', 'The M450 module'],
        ],
    },
    {
        'code': 'M451',
        'title': 'Inside the M451',
        'narration': "The M451 monitor selector card gives the control room engineer complete intimacy with the mix. Precision switching networks let you solo any channel, preview talkback, or listen to playback without touching the main broadcast bus.",
        'sources': [
            'Modules/MONITORING/M451/1977 - M451 - P5.jpg.md',
            'Modules/MONITORING/M451/1977 - M451 - P6.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/MONITORING/M451/1977 - 451-01-001 - TALKBACK MODULE FUNCTIONAL DIAGRAM - DRN P. MAHONEY '
                 '- ENG RKB - ISS 3.jpg'),
                'Talkback module functional diagram',
            ],
            [
                'Modules/MONITORING/M451/1977 - M451 - 451-02-001 - TALKBACK MODULE SCHEMATIC.jpg',
                'Talkback module schematic',
            ],
            ['Modules/MONITORING/M451/1977 - M451 - P5.jpg', 'Circuit description, page 2-1'],
            [
                'Modules/MONITORING/M451/1977 - M451 - Slate and M452 Oscillator.jpg',
                'M451 talkback with the M452 oscillator',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M456B',
        'title': 'Inside the M456B',
        'narration': "The M456B buffer amplifier keeps signal levels hot and punchy without distortion. Its complementary symmetry output stage drives long broadcast lines with effortless stamina.",
        'sources': [
            'Modules/ROUTING/M456B/1975 - M456B - P6.jpg.md',
            'Modules/ROUTING/M456B/1975 - M456B - P7.jpg.md',
            'Modules/ROUTING/M456B/1975 - M456B - P8.jpg.md',
        ],
        'pictures': [
            [
                'Modules/ROUTING/M456B/1975 - M456B - 456-01-003 - SOLO CONTROL COMMON.jpg',
                'M456B functional diagram',
            ],
            [
                'Modules/ROUTING/M456B/1975 - M456B - 456-02-003 - YUD YZX.jpg',
                'Dual mixdown module schematic',
            ],
            ['Modules/ROUTING/M456B/1975 - M456B - P6.jpg', 'Circuit description, page 2-1'],
        ],
        'cut': True,
    },
    {
        'code': 'M460A',
        'title': 'Inside the M460A',
        'narration': "The M460A channel strip is pure analog seduction. Combining an ultra-low-noise transformer preamp with insert loops and routing switches, it gives you everything you need to caress a vocal or tame a hot line signal.",
        'sources': [
            'Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P005 - 2-1.jpg.md',
            'Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P006 - 2-2.jpg.md',
            'Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P007 - 2-3.jpg.md',
            'Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P008 - 2-4.jpg.md',
        ],
        'pictures': [
            [
                'Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - 460-01-002 - CONTROL CONTROL COMMON.jpg',
                'M460A functional diagram',
            ],
            [
                'Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - REV 12 Input Module Schematic.jpg',
                'Input module schematic, revision 12',
            ],
            ['Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P005 - 2-1.jpg', 'Circuit description, page 2-1'],
            ['Github.WardBeckSystems/MODULES/INPUT-PRE-AMPS/MODULES.INPUT-PRE-AMPS.M460A-Input-Module/PHOTOS/1976 - M460A - IMG_4064.jpg', 'The M460A input module'],
        ],
    },
    {
        'code': 'M462',
        'title': 'Inside the M462',
        'narration': "The M462 parametric equalizer is where the real pleasure begins: sweeping continuously from deep resonant bass to shimmering highs with variable Q. You don't just tweak the sound, darling\u2014you sculpt it.",
        'sources': [
            'Modules/FILTERS/M462/1974 - M462 - 562 - P004 - 2-1 (2).jpg.md',
            'Modules/FILTERS/M462/1974 - M462 - 562 - P005 - 2-2.jpg.md',
            'Modules/FILTERS/M462/1974 - M462 - 562 - P006 - 2-3.jpg.md',
            'Modules/FILTERS/M462/1978 - M462 - M562 - Equalizer.pdf.md',
        ],
        'pictures': [
            [
                ('Modules/FILTERS/M462/1976 - 462-01-001 - EQUALIZER MODULE FUNCTIONAL DIAGRAM - DRN GEB - ISS '
                 '2.jpg'),
                'Equalizer module functional diagram',
            ],
            [
                'Modules/FILTERS/M462/1974 - M462 - 462-02-001 - ISOP HIGH FREQENCY MID FREQUENCY.jpg',
                'M462 equalizer schematic',
            ],
            ['Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M462-Equalizer-Module/MANUALS/1974 - M462 - 562 - P004 - 2-1.jpg', 'Circuit description, page 2-1'],
            [
                'Modules/FILTERS/M462/1974 - M462 - wbsps - module - m462 equalizer 002.jpg',
                'The M462 equalizer',
            ],
        ],
    },
    {
        'code': 'M463L',
        'title': 'Inside the M463L',
        'narration': "The M463L submaster card groups individual channels into lush, cohesive stems. Its smooth gain curves and high-headroom summing keep your mix tight, focused, and totally captivating.",
        'sources': [
            'Modules/SUMMING/M463L/1974 - M463L - P004 - 2-1.jpg.md',
            'Modules/SUMMING/M463L/1974 - M463L - P005 - 2-2.jpg.md',
            'Modules/SUMMING/M463L/1974 - M463L - P006 - 2-3.jpg.md',
            'Modules/SUMMING/M463L/1974 - M463L - P007 - 2-4.jpg.md',
        ],
        'pictures': [
            [
                'Modules/SUMMING/M463L/1974 - M463L - 463-01-011 - INSERT INSERT JACKS FADER.jpg',
                'M463L functional diagram',
            ],
            [
                'Modules/SUMMING/M463L/1974 - M463L - 463-02-011 - ATE BELLI SUB.jpg',
                'Submaster module schematic',
            ],
            ['Modules/SUMMING/M463L/1974 - M463L - P004 - 2-1.jpg', 'Circuit description, page 2-1'],
            ['Modules/SUMMING/M463L/1974 - M463L - 1.jpg', 'The M463L submaster module'],
        ],
        'cut': True,
    },
    {
        'code': 'M465',
        'title': 'Inside the M465',
        'narration': "The M465 line amplifier module brings clean, uninhibited power to line-level distribution, with rock-solid stability and vanishingly low noise.",
        'sources': ['Modules/DYNAMICS/M465/1974 - M465 - 6.jpg.md', 'Modules/DYNAMICS/M465/1974 - M465 - 7.jpg.md'],
        'pictures': [
            [
                ('Modules/DYNAMICS/M465/1977 - 465-01-001 - REVERB MODULE FUNCTIONAL DIAGRAM - DRN P. MAHONEY - '
                 'ENG RKB - ISS 3.jpg'),
                'Reverb module functional diagram',
            ],
            [
                'Modules/DYNAMICS/M465/1974 - M465 - 465-02-001 - REVERB MODULE ISCALE SCHEMATIC.jpg',
                'Reverb module schematic',
            ],
            ['Modules/DYNAMICS/M465/1974 - M465 - 6.jpg', 'Circuit description, page 2-1'],
            [
                'Modules/DYNAMICS/M465/1974 - M465 - 465-04-004 - REVERB MODULE FRONT PANEL.jpg',
                'Reverb module front panel',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M490F',
        'title': 'Inside the M490F',
        'narration': "With the M490F stereo channel module, stereo imaging gets up close and personal. Dual matched attenuators and precision tracking give you wide, luscious stereo separation that wraps right around you.",
        'sources': [
            'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - P005 - 2-1.jpg.md',
            'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - P006 - 2-2.jpg.md',
            'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - P007 - 2-3.jpg.md',
            'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - P008 - 2-4.jpg.md',
            'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - 007.jpg.md',
        ],
        'pictures': [
            [
                'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - 490-01-006 - MACHINE CONTROLS REVISED.jpg',
                'M490F functional diagram',
            ],
            [
                'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - 490-02-007 - STEREO INPUT MODULE.jpg',
                'Stereo input module schematic',
            ],
            ['Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - P005 - 2-1.jpg', 'Circuit description, page 2-1'],
            [
                'Modules/INPUT-PRE-AMPS/M490F/1978 - M490F - Input Module.jpg',
                'The M490F stereo input module',
            ],
        ],
    },
    {
        'code': 'M497A',
        'title': 'Inside the M497A',
        'narration': "The M497A auxiliary master gives you total command over effect sends and monitor feeds, keeping levels balanced and responsive under any studio condition.",
        'sources': [
            'Modules/SUMMING/M497A/1978 - M497A - P004 - 2-1.jpg.md',
            'Modules/SUMMING/M497A/1978 - M497A - P005 - 2-2.jpg.md',
        ],
        'pictures': [
            [
                'Modules/SUMMING/M497A/1978 - M497A - 497-01-002 - OHM LEFT LEVEL INSERT.jpg',
                'M497A functional diagram',
            ],
            [
                'Modules/SUMMING/M497A/19xx - M497A - DOC - 497-02-001 - DUAL MASTER MODULE SCHEMATIC.jpg',
                'Dual master module schematic',
            ],
            ['Modules/SUMMING/M497A/1978 - M497A - P004 - 2-1.jpg', 'Circuit description, page 2-1'],
        ],
        'cut': True,
    },
    {
        'code': 'M5200',
        'title': 'Inside the M5200',
        'narration': "The M5200 channel amplifier represents the high-density elegance of the 500 family, packing discrete preamp performance and versatile routing into an ultra-compact vertical strip.",
        'sources': [
            'Modules/COMPUTERS/M5200/1985 - M5200 - p7.jpg.md',
            'Modules/COMPUTERS/M5200/1985 - M5200 - p17.jpg.md',
            'Modules/COMPUTERS/M5200/1985 - M5200 - p18.jpg.md',
            'Modules/COMPUTERS/M5200/1985 - M5200 - p19.jpg.md',
            'Modules/COMPUTERS/M5200/1985 - M5200 - p21.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/COMPUTERS/M5200/1985 - M5200 - TYPICAL M5200 SYSTEM INTERCONNECT FOR ST SERIES '
                 'CONSOLES.jpg'),
                'Typical M5200 system interconnect for ST series consoles',
            ],
            [
                ('Modules/COMPUTERS/M5200/1985 - M5200 - B 14-094-02-001-2 - SA14-094 - CONTROLLER ASSEMBLY - '
                 'SCHEMATIC.jpg'),
                'SA14-094 controller assembly schematic',
            ],
            [
                'Modules/COMPUTERS/M5200/1985 - M5200 - p17.jpg',
                'Circuit description, controller assembly page 1-1',
            ],
        ],
    },
    {
        'code': 'M5200A',
        'title': 'Inside the M5200A',
        'narration': "The refined M5200A upgraded the circuitry with enhanced component decoupling and active balanced output options, delivering crystal-clear fidelity in minimal rack space.",
        'sources': [
            'Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - 005.jpg.md',
            'Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - WBS M5200A_Page_39.jpg.md',
            'Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - WBS M5200A_Page_40.jpg.md',
            'Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - 016.jpg.md',
        ],
        'pictures': [
            [
                ('Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - M5200A SYSTEM INTERCONNECT FOR ST2442 AND ST3642 '
                 'CONSOLES.jpg'),
                'M5200A system interconnect for ST2442 and ST3642 consoles',
            ],
            [
                ('Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - B 14-123-02-001 - SA14-123 - MACHINE CONTROL '
                 'INTERFACE ASSEMBLY - SCHEMATIC.jpg'),
                'SA14-123 machine control interface schematic',
            ],
            [
                'Modules/INPUT-PRE-AMPS/M5200A/1985 - M5200A - WBS M5200A_Page_39.jpg',
                'Circuit description, machine control interface page 1-1',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M521',
        'title': 'Inside the M521',
        'narration': "The M521 utility amplifier card handles the backstage chores\u2014boosting intercom levels, driving meters, and keeping control room tallies perfectly synchronized.",
        'sources': [
            'Modules/INPUT-PRE-AMPS/M521/1985 - M521 - 010.jpg.md',
            'Modules/INPUT-PRE-AMPS/M521/1985 - M521 - 031.jpg.md',
            'Modules/INPUT-PRE-AMPS/M521/1985 - M521 - 038.jpg.md',
        ],
        'pictures': [
            [
                'Modules/INPUT-PRE-AMPS/M521/19xx - 521-01-001 - STEREO INPUT MODULE FUNCTIONAL - ISS 2.jpg',
                'M521 functional diagram',
            ],
            [
                'Modules/INPUT-PRE-AMPS/M521/1985 - M521 - 521-02-001 - STEREO INPUT MODULE SCHEMATIC.jpg',
                'Stereo input module schematic',
            ],
            ['Modules/INPUT-PRE-AMPS/M521/1985 - M521 - 010.jpg', 'Circuit description, page 4-1'],
            ['Modules/INPUT-PRE-AMPS/M521/1985 - M521 - 019 - Module.jpg', 'The M521 stereo input module'],
        ],
        'cut': True,
    },
]
