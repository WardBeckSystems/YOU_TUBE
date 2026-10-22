"""Episode 2: The Console Years. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 2,
    'title': 'The Console Years',
    'span': (1972, 1989),
    'runtime': '10 min',
    'logline': ('From the 440 channel amps to the 450 summing family, the 460 series and the M461 transportables, '
     'the 470 L-series, the 490 stereo cards, microCOM, and the 500 series that came and went.'),
    'timeline': [
        (
            1971,
            'M441 channel amplifier: the 440 series, the first console input cards.',
            'Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - Archived - wbsps - promo - m441m pre-amp - 001.jpg',
        ),
        (
            1972,
            'M463 submaster: the start of the summing family.',
            'Modules/SUMMING/M463A/1972 - M463A - wbsps - module - m463a submaster module 001.jpg',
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
            'Modules/ROUTING/M457/1975 - M457 - IMG_3190.jpg',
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
            'Modules/INPUT-PRE-AMPS/M490E/1978 - M490E - wbsps - module - M490e 001.jpg',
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
            'Modules/FILTERS/M562C/1985 - M562C - IMG_2967.jpg',
        ),
        (
            1986,
            'M524A console programming computer, M5201 machine control.',
            'Modules/COMPUTERS/M524A/1986 - M524A - IMG_3138.jpg',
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
            ("The 460 Series ad has two words under a console: 'Unmistakably Ward-Beck.' By the mid-seventies "
             'you could spot one across a control room. Some people call it the Canadian Neve. We call Neve '
             'the British Ward-Beck. This episode covers how they got there, one module family at a time.'),
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - 460 Series.png', "'460 Series: Unmistakably Ward-Beck'"),
            ],
        ),
        (
            'The 440s: first channel amps',
            ('The M441 channel amplifier is dated 1971 and the M441M follows in 1973. These are the input '
             'cards in early consoles like the T1202, job 73050, which has 69 drawings in the archive.'),
            [
                (
                    'Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - Archived - wbsps - promo - m441m pre-amp - 001.jpg',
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
            ('A console is more than its inputs. The 450 family does the work in the middle: the M450 program '
             'summing amplifier, the M451 talkback, the M452 oscillator, the M453 cue amp, the M455 auxiliary, '
             'the M456 mixdown and the M457 pre-mixer. Next to them is the M463 submaster, which turns up in '
             'nearly every big desk of the decade.'),
            [
                ('Modules/ROUTING/M457/1975 - M457 - IMG_3190.jpg', 'M457 pre-mixer modules'),
                (
                    'Modules/SUMMING/M463A/1972 - M463A - wbsps - module - m463a submaster module 001.jpg',
                    'M463A submaster',
                ),
            ],
        ),
        (
            'The 460 series',
            ('1974 is the big year: input modules M460C through M460T, the M462 equalizer, the M465 reverb '
             'module. Then the M460A and B, the M464 high- and low-pass filter, the M466 compressor and the '
             'M467 noise gate. The colour-capped knobs are where the look comes from. The 460 brochure shows '
             'who was buying: network television, educational broadcasters, film houses.'),
            [
                (
                    ('ADVERTISEMENTS/wbsps - promo - brochure 002 - 460 Series/19xx - AD - wbsps - promo - brochure '
                     '002 - 001.jpg'),
                    '460 Series brochure',
                ),
                ('Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - IMG_4064.jpg', 'M460A input module'),
                (
                    'Modules/FILTERS/M462B/1974 - M462B - wbsps - module - m462b equalizer 003.jpg',
                    'M462B equalizer',
                ),
                ('Modules/DYNAMICS/M466/1976 - M466 - IMG_4628.jpg', 'M466 compressor-limiters'),
                (
                    'Modules/DYNAMICS/M467/1976 - M467 - wbsps - module - m467 noise gate and meter module 002.jpg',
                    'M467 noise gate and meter',
                ),
            ],
        ),
        (
            'Client spotlight: CFTO, job 76045',
            ('CFTO-TV in Toronto was there in 1971 and came back for job 76045: 149 drawings using M450, M452, '
             "M455, M456, M461, M462, M463, M464 and M466. It's the 460 series being put to work for a "
             'major-market TV station.'),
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
            ('Then broadcasting goes on the road. The M461 input sits in a portable frame, the M1002 '
             'ten-channel console, with the M1203 twelve-channel model beside it. The ad says the M1002 '
             "'earned an enviable reputation' at the 1976 Summer and Winter Olympics, where ABC and CBC used "
             "it for network coverage. Studio quality, 'available from stock', a phrase you rarely see from a "
             'company whose whole pitch was custom work.'),
            [
                ('Modules/INPUT-PRE-AMPS/M461/1975 - M461 - IMG_3540.jpg', 'M461 input module'),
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
                    'Modules/METER/M405/1975 - M405 - wbsps - module - m405 test meter.jpg',
                    'M405 portable extended-range VU meter',
                ),
            ],
        ),
        (
            'The 470s and the L-series',
            ('In 1977 the M470 input module arrives with the L-series consoles: the L2042 (job 77012) and the '
             'L3242 (job 77038). Then come the L3242A and L2042A, and the 7000-series intercom alongside. In '
             '1979 Maryland ordered an L3242A, job 790236, which left 234 drawings. These desks are still in '
             "use. Ward-Beck built them as if they expected a fight, and that's where this series ends up."),
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - l3242.jpg', 'L3242 ad'),
                (
                    'Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - wbsps - module - m470a input module 003.jpg',
                    'M470A input module',
                ),
                (
                    'Modules/COMMUNICATION/M7000/1977 - M7000 - promo - 7000 series - 001.jpg',
                    '7000-series intercom',
                ),
            ],
        ),
        (
            '1978: Ampex',
            ('At the 1978 NAB convention Ampex signed a letter of intent to acquire Ward-Beck Systems. '
             "Engineering didn't slow down: that year brought the M490 stereo inputs, the M497 dual master and "
             'the M479 dual aux. Stereo was arriving in television.'),
            [
                (
                    'Modules/INPUT-PRE-AMPS/M490E/1978 - M490E - wbsps - module - M490e 001.jpg',
                    'M490E stereo input',
                ),
            ],
        ),
        (
            'Intercoms go digital: microCOM',
            ('Alongside the consoles, Ward-Beck had been building intercom since its first CBC job, and in '
             '1981 the intercom got a microprocessor: microCOM.'),
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - microcom.jpg', 'microCOM ad'),
            ],
        ),
        (
            'The 500 series came and went',
            ('In the eighties the 500 series takes over the stereo consoles: the M520 and M521 inputs, the '
             'M523 submaster, the M562C stereo EQ, and the M524A, a programming computer in a module. These '
             "cards went into the ST2442 and ST3642 consoles, the 'ubiquitous ST', and job 880134 for CFTO, "
             'with 190 drawings. The 500 numbers stay in use into the mid-nineties and then stop.'),
            [
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - Ward Becks Ubiquitous ST.png',
                    "'Ward-Beck's Ubiquitous ST!'",
                ),
                ('Modules/FILTERS/M562C/1985 - M562C - IMG_2967.jpg', 'M562C stereo EQ'),
                ('Modules/COMPUTERS/M524A/1986 - M524A - IMG_3138.jpg', 'M524A console programming module'),
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - ad - LS series 000 Console.jpg',
                    'LS series microprocessor-controlled stereo TV console',
                ),
            ],
        ),
        (
            'The technology: microprocessors move into the console',
            ('In the eighties the computer moves into the console. MicroCOM used microprocessor-controlled '
             'crosspoints that could be reprogrammed show by show, at ABC Hollywood, the CBC, in England and '
             'at WLS. MicroCOM II added PC software for building matrix, terminal, group and IFB files and '
             'loading them into the system. The ST console offered a 4-band EQ, an integral routing switcher, '
             'a central microprocessor controller, a programming keyboard, alphanumeric displays, a peak '
             'annunciator and an audio-follow-video interface, in 24-, 36- or 48-channel frames. The M524A put '
             "the programming computer and its display screens in a module. Ward-Beck's own LS series brochure "
             "calls it a 'fourth generation console system', built for stereo TV, ENG sources, one-inch tape "
             'and the mix-minus feeds needed for IFB to talent and talk-show callers. On the faders, the '
             'L-series drawings specify Penny & Giles.'),
            [
                (
                    'ADVERTISEMENTS/19xx - AD - WBSPS - AD - LS series 002.jpg',
                    "LS series: 'fourth generation console system'",
                ),
                (
                    ('Modules/COMPUTERS/M524/1986 - 524-03-103 - M524A Front Panel Display Screens - DRN MRW - ENG MRW '
                     '- ISS 1.jpg'),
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
            ("Job 880651, TVOntario's M1204B, uses the familiar M450, M451, M461 and M462 cards. Fifteen years "
             'of module families, still sitting side by side in one frame.'),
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
        'narration': ('Every mix has to land somewhere, and in a Ward-Beck console that place was often the M450. It '
         'sits where the channels meet on the mixing bus, or wherever a line needs gain. Two halves of an '
         'integrated circuit, backed by power booster transistors, form a balanced summing input that sits '
         'virtually at ground, so many fifteen kilohm mixing resistors can feed it without interacting. As '
         'a summing amplifier it runs at unity gain; as a program amplifier, twenty-four to forty '
         'decibels, set by strapping at the connector, not inside the card. A twelve decibel per octave '
         'low-pass filter trims everything above the audio band, and an actively balanced output delivers '
         'up to plus thirty decibels above a milliwatt into six hundred ohms. Any M450 could replace any '
         "other. The archive places it in CFTO's nineteen seventy-six console and Maryland."),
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
        'narration': ('Behind the glass, the producer needs a voice in the studio, and on tape. The M451 talkback '
         'module is that voice. It accepts two microphones, each with its own transformer and transistor '
         'preamplifier, followed by solid-state muting switches that stay off until grounded, so control '
         'can be extended to a remote producer station. The two are summed into an amplifier with a '
         "transistor across its input as the compressor's attenuating element; a threshold control, a "
         'rectifier and a filtered control voltage keep the level in check. An actively balanced output '
         'delivers plus eight decibels above a milliwatt, and four pushbuttons route it to four '
         'destinations. A built-in twenty-five hertz oscillator, about twenty decibels below program '
         'level, slates each take. The archive lists the M451 in more than ten jobs, from Maryland to TVO '
         'and CHIN Radio.'),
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
        'narration': ('In a multitrack console, the engineer has to hear the mix long before it is finished. The M456B '
         "dual mixdown module builds that monitor mix: two channels, each fed by the console's direct "
         "outputs or the tape machine's playback, feeding a stereo bus for the monitoring system. A "
         'solid-state switch picks the source; ground one pin and the two trade places, while a sync '
         'button hands switching to a separate control path for overdubs. Buffer amplifiers and an '
         'actively balanced stage drive the fader, and a booster with fifteen decibels of gain recovers '
         'its in-hand loss. A pan control feeds left and right, with direct, solo, prefade reverb send and '
         'foldback outputs. A relay lets the meter watch either source, independent of what is heard. '
         'Overdubs and playback checks became one button, not a patch bay.'),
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
        'narration': ('The M460A is where a microphone or line first enters the console, and where it is shaped before '
         'joining the mix. An input selector chooses microphone, microphone through a twenty decibel pad, '
         'or a thirty thousand ohm line input, all transformer coupled. A low-noise preamplifier with '
         'thirty decibels of sensitivity range follows, then a twelve decibel per octave high-pass filter, '
         'adjustable from twenty-five to two hundred fifty hertz. The equalizer gives plus or minus '
         'fifteen decibels in three bands: high shelving from one point six to twenty-five kilohertz, a '
         'mid peaking band with adjustable Q, and lows from twenty-five to four hundred hertz. It adds '
         'in-phase or out-of-phase correction signals to the original, which the manual credits for its '
         'low noise and distortion. An insert point, phase reversal, fader, booster, pan and sends '
         'complete the channel.'),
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
            ['Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - IMG_4064.jpg', 'The M460A input module'],
        ],
    },
    {
        'code': 'M462',
        'title': 'Inside the M462',
        'narration': ('Not every channel carried its own tone controls, so Ward-Beck built the M462 equalizer as a '
         'module that could be switched into a signal path. A preamplifier sets overall gain to unity, '
         'then four cascaded summing amplifiers mix the original signal with correction signals from three '
         'band-pass filters, each fed in or out of phase by a cut and boost control worth fifteen decibels '
         'either way. Highs run from one point six to twenty-five kilohertz, shelving or peaking with a Q '
         'from two to ten; mids from zero point four to six point four kilohertz, always peaking; lows '
         'from twenty-five to four hundred hertz. A make-before-break insert button keeps switching free '
         'of clicks, and a current-limited supply filter isolates it from the power rails. The archive '
         'lists the M462 at CFTO, Maryland, TVO and the Toronto Transit Commission.'),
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
            ['Modules/FILTERS/M462/1974 - M462 - 562 - P004 - 2-1.jpg', 'Circuit description, page 2-1'],
            [
                'Modules/FILTERS/M462/1974 - M462 - wbsps - module - m462 equalizer 002.jpg',
                'The M462 equalizer',
            ],
        ],
    },
    {
        'code': 'M463L',
        'title': 'Inside the M463L',
        'narration': ('Between the inputs and the master, a big console gathers its sources, all the drums, all the '
         'voices, onto submasters. The M463L takes one of those groups and treats it like a channel of its '
         'own. The group arrives at the current nodes of a summing amplifier, then passes through the same '
         'correction-signal equalizer as the input modules, fifteen decibels of cut or boost in three '
         'bands. An output amplifier feeds an insert point ahead of the submaster fader, and a booster '
         'with thirty-three decibels of gain recovers the fader loss. Its direct output drives the '
         'submaster meter and monitoring, while pan and four assignment switches send it to the masters. A '
         'relay can inject an external slate. One fader could now ride a whole section of the mix. The '
         "archive lists the M463 family in CFTO's nineteen seventy-six console."),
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
        'narration': ("Before digital reverb, space came from a real echo chamber, and the M465 was the console's "
         'doorway to it. Its send section takes the reverb send bus through a master level control into a '
         'booster amplifier that raises the combined signal to line level, with a V U meter reading zero '
         'at plus eight decibels above a milliwatt into six hundred ohms. The return section brings the '
         'chamber back through an on switch and a fader, where another booster recovers the fifteen '
         'decibel in-hand loss and drives pan, left and right, and direct outputs. A foldback output, '
         'prefade or postfade, lets performers hear the room, and both send and return can be soloed. A '
         'current-limited supply filter isolates it from the twenty-five volt rails. The archive ties it '
         'to job seventy-four zero seventy-six.'),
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
        'narration': ('As radio went stereo, a single fader had to carry two matched channels. The M490F stereo input '
         'module selects one of two stereo sources and delivers them to the program mixing buses. Each '
         'side has a balanced insert for an equalizer or compressor, then a preamplifier presenting about '
         'thirty thousand ohms, with twenty decibels of sensitivity range. One stereo attenuator handles '
         'both sides. A CMOS analog switch turns the channel on, and off with more than one hundred '
         'decibels of attenuation. A balance control raises one side while lowering the other, keeping '
         'total power essentially constant, and cue feeds bridge the attenuator input without disturbing '
         'the program. A CMOS flip-flop latches channel on and off, takes remote commands, and closes '
         'contacts to start and stop tape machines. The archive lists the M490F in R-series radio console '
         'literature.'),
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
        'narration': ('At the end of the chain, everything the console has mixed must leave as a clean, strong program '
         'feed. The M497A dual master module receives the left and right mixing buses and supplies the '
         "console's main program outputs. Each channel enters at the current nodes of a summing amplifier, "
         'actively balanced in and out at a nominal zero decibels above a milliwatt. A balanced insert '
         'point accepts an external equalizer, filter or compressor. A front panel master level control '
         'feeds an output amplifier with twenty-nine decibels of gain, producing plus eight at line level, '
         'and a six hundred ohm divider splits it into two outputs, each able to drive plus twenty-four. A '
         'separate output feeds the stereo monitor module and a V U meter, and a mono output combines both '
         'channels. One module delivered stereo, mono and monitoring at once.'),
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
        'narration': ('By the mid-eighties, a Ward-Beck console had a brain. The M5200 controller is the central, '
         'microprocessor-based unit of the ST series of stereo television consoles, supervising channel '
         'muting, the monitoring channels and optional programmers, overload displays and routing '
         'switchers. At its heart is an N S C eight hundred CMOS microprocessor running the Z eighty '
         'instruction set, with its operating system in programmable read-only memory and the mute and '
         'machine control codes kept in electrically erasable memory. A comparator senses a sagging supply '
         'and halts the processor before power is lost; a battery-backed timer then decides whether a '
         'brief interruption should restore the console exactly as it was, or a long outage should leave '
         'everything safely shut down. A hardware watchdog resets the processor if the software ever goes '
         'astray. For the operator, the console could now remember itself.'),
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
        'narration': ('The M5200A carried the same controller brain, and reached further into the station, adding '
         'integrated machine start and stop control for the ST console channels. Its machine control '
         'interface assembly adds three more buffered data ports, plus two ports of discrete control. '
         'Sixteen inputs are each isolated by an optocoupler, operated by twelve to twenty-four volts and '
         'protected against reversed polarity. Sixteen outputs are dry relay contacts, each switching '
         'twenty-four volts at fifty milliamps, driven from latches. If the operating system stops '
         'refreshing a watchdog timer, those latches are disabled and all external controls are released. '
         'A channel could now start a tape machine, and a stray command never reached the outside world. '
         "The archive lists the M5200A with CFTO's ST console of nineteen eighty-eight and the ST "
         'twenty-four forty-two and thirty-six forty-two layouts.'),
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
        'narration': ("In the ST series, the stereo input channel became a partner to the console's computer. The M521 "
         'selects between two stereo sources, with a phase reversal switch for the right channel and a '
         'sense contact that reports the selection to the control system. A preamplifier subassembly '
         'provides sensitivity, high-pass filters and stereo mode, then an insert point built for the '
         'M522A stereo equalizer. The channel amplifier uses field-effect transistor switches, with a '
         'capacitor setting how gently they turn on and off, then an actively balanced output to the '
         'stereo fader and a fifteen decibel booster. A logic control assembly latches channel and solo '
         'states and reports tallies over a data bus. The operator got a channel that answered both a '
         "button and the controller. The archive lists it with CFTO's ST console and the Red Deer job."),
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
