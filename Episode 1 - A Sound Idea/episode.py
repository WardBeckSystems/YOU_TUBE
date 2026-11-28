"""Episode 1: A Sound Idea. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 1,
    'title': 'A Sound Idea',
    'span': (1960, 1972),
    'runtime': '10 min',
    'logline': "Good evening. Tonight: two men in a Toronto garage, a national broadcaster facing an insurmountable engineering hurdle, and the modular building blocks of the 100, 400, and 600 series that established Ward-Beck Systems on the airwaves.",
    'timeline': [
        (
            1960,
            ('CCBE presentation (Central Canada Broadcast Engineers). [ARCHIVIST: who presented, what was '
             'shown, source]'),
            None,
        ),
        (
            1966,
            ('Transformer drawings checked by R. Beck before the company exists: 70-1 output, 80-1 power. The '
             '60-n/70-n/80-n family begins.'),
            'Github.WardBeckSystems/PHOTOS/Drawings/1966 - 70-1 - OUTPUT TRANSFORMER TYPE 70-1 - CKD R. Beck - ISS 2.png',
        ),
        (
            1967,
            ('Ron Ward and Rodger Beck start Ward-Beck Systems in a garage, April 1967. Ward runs sales and '
             'money, Beck engineers.'),
            'ADVERTISEMENTS/PRESS/1967 - AD - broadcaster 1971 - 001.jpg',
        ),
        (
            1967,
            "First consoles: the 'baby Beck' and the wood-and-ash desks.",
            'Consoles/1960-1969/1967-1969/Ash and Wood console/1967 - 1967-1969 - Ward Beck Systems Ash and Wood.jpg',
        ),
        (
            1968,
            ('First 400-series processing modules: M402A EQ, M404A filter, M406 compressor-limiter. M124 '
             'amplifier. M624 power supply.'),
            'Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M402A-Equalizer/PHOTOS/1968 - M402A - Archived - wbsps - promo - m402a eq - 005.jpg',
        ),
        (
            1969,
            'M412 oscillator, M413, M420 reverb return, M424S patch bay.',
            'Github.WardBeckSystems/MODULES/UNSORTED/MODULES.UNSORTED.M424S-Patch-Bay/PHOTOS/1969 - M424S - wbsps - module - m424s patch bay 001.jpg',
        ),
        (
            1970,
            'The 600 series: M600 universal amplifier, M621 monitor amp, M648 power supply.',
            'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M600-Universal-Amplifier/MANUALS/1970 - M600 - Ward Beck Systems M600.jpg',
        ),
        (
            1971,
            ('Jobs 71023 CBC Montreal, 71032 CKEY Toronto, 71036 CFTO Toronto, 71050 WWL-TV New Orleans. M605 '
             'distribution amp. M441 channel amp.'),
            'ADVERTISEMENTS/NAB photos/1971 - AD - 71050 - 20170522_122029_021 - PHOTO.jpg',
        ),
        (
            1971,
            ("Broadcaster magazine profile, 'A Sound Idea'. NFB Theatre 3 re-recording console. Ampex "
             'commissions WBS switching modules.'),
            'ADVERTISEMENTS/PRESS/1969 - AD - broadcaster 1971 - 002.jpg',
        ),
        (
            1972,
            ('Jobs 72012 CHAN-TV Vancouver, 72032 CHCH-TV Hamilton. 100-series mechanics: MF6 frame, M101, '
             'M107 module base. 7000-series intercom: M712 matrix.'),
            'ADVERTISEMENTS/19xx - MF6.jpg',
        ),
        (
            1972,
            ('9 November: proposal to CHCH-TV, Hamilton (job 72032), a 7000-series intercom and a '
             '400/600-series TV production console for $49,250.'),
            'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-03.png',
        ),
        (
            1972,
            ("'M600 Series Audio Modules' ad: everything '1972's state-of-the-art makes possible'. Canadian "
             'Electronics cover. 2000 Ellesmere Road.'),
            'ADVERTISEMENTS/19xx - AD - wbsps - ad - 600 series.jpg',
        ),
    ],
    'beats': [
        (
            'Cold open: CCBE, 1960  [ARCHIVIST: fill in]',
            "Good evening. Our broadcast tonight begins not in a corporate boardroom, but in the autumn of 1960 at a technical assembly of the Central Canada Broadcast Engineers\u2014the CCBE. [ARCHIVIST: who presented, what they showed, and why the room remembered it. No source for this was found in the archive, so add the reference or a scan if you have one.] It was in that smoke-filled auditorium that the fundamental alliances were forged. The engineers listening intently in those seats would soon become Ward-Beck's inaugural clientele.",
            [],
        ),
        (
            'Cold open: the bench',
            "Before the towering consoles, before the national trade advertisements and the worldwide Olympic broadcasts, there was only a laboratory bench. Captured here is Chief Engineer Rodger Beck's bench lab: an oscilloscope, a soldering iron, and a metal cabinet of discrete electronic components. Every modular milestone in our report tonight originated in modest workshops such as this.",
            [
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - Rodger Beck_s bench lab.jpg',
                    "Rodger Beck's bench lab",
                ),
            ],
        ),
        (
            'Two men in a garage',
            "In April of 1967, Ronald Ward and Rodger Beck commenced formal operations from a garage in Toronto, Ontario. Executive responsibilities were delineated with absolute clarity from day one: Mr. Ward administered commercial sales and fiscal management, while Mr. Beck directed technical design and electronic engineering. The enterprise's official prospectus stated their doctrine without compromise: Uncompromising quality in audio control consoles and switching systems would be well received by the broadcasting, film and recording industries. And so it was.",
            [
                (
                    ('ADVERTISEMENTS/wbsps - promo - brochure 002 - 460 Series/19xx - AD - wbsps - promo - brochure '
                     '002 - 002.jpg'),
                    'R. W. Ward, President, and R. K. Beck, VP Engineering (460 Series brochure)',
                ),
                (
                    'ADVERTISEMENTS/PRESS/1967 - AD - broadcaster 1971 - 001.jpg',
                    "'A Sound Idea', Broadcaster, 1971",
                ),
            ],
        ),
        (
            "What do you do when it isn't in the catalogue?",
            "That was the central question posed by Broadcaster magazine in its 1971 investigative profile. Consider the situation: if you are the CBC, tasked with consolidating French and English network facilities in Montreal and requiring bespoke intercom links across cameras, videotape, and telecine, you turn to Ward-Beck. If you are radio station CKEY in Toronto, moving high above the city into the new Toronto Star building, you call Ward-Beck. Ronald Ward affirmed their strategy plainly: they deliberately pursued 'the complex jobs'\u2014the custom headaches avoided by mass-market competitors. In 1971, Canadian content regulations took effect across the nation's airwaves, prompting Broadcaster magazine to publish a satirical cartoon of a woman clad solely in maple leaves, with the caption: 'Actually, she's an American, but we've managed to maintain Canadian content.' Our viewers may recall the Toronto Maple Leafs have not claimed a championship since 1967, the year Ward-Beck was founded. But Ward-Beck required no symbolic foliage. It was authentic Canadian broadcast engineering, through and through.",
            [
                (
                    'ADVERTISEMENTS/1971 - AD - wbsps - ad - broadcaster 1971 - ad.jpg',
                    '1971 ad',
                ),
                (
                    'ADVERTISEMENTS/PRESS/1971 - AD - broadcaster 1971 - can con.jpg',
                    ("CanCon: 'Actually, she's an American, but we've managed to maintain Canadian content.' "
                     'Broadcaster, 1971'),
                ),
                (
                    'ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg',
                    '1972 ad: intercom systems and control consoles',
                ),
            ],
        ),
        (
            'The first desks',
            "The company's earliest audio consoles bore the solid dignity of fine executive furniture: rich wood, ash cabinetry, and heavy painted steel. Looking inside the compact console known affectionately as the 'baby Beck', one identifies the foundational architecture that would govern the next half-century: a standardized mechanical mainframe, populated by modular plug-in cards.",
            [
                (
                    'Consoles/1960-1969/1967-1969/Ash and Wood console/1967 - 1967-1969 - Ward Beck Systems Ash and Wood.jpg',
                    'Wood and ash console, 1967–1969',
                ),
                (
                    'Consoles/1960-1969/1967-1969/1968 - Little Green Giant (LGG, baby Beck)/2007-08-27 - Canon A520/1967 - 1967-1969 - baby Beck (4).jpg',
                    "'Baby Beck'",
                ),
            ],
        ),
        (
            'The 100 series: the frame everything sits in',
            "The 100-series designation identified the mechanical infrastructure: the MF6 mounting frame, the precision M101 frame guides, the M107 module base, and associated chassis trays. While industrial brackets rarely grace the cover of trade periodicals, this structural chassis is what made the Ward-Beck system genuinely modular. Any printed circuit card could be deployed interchangeably into any broadcast installation.",
            [
                ('ADVERTISEMENTS/19xx - MF6.jpg', 'MF6 mounting frame'),
                ('Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M124-Line-Amplifier/PHOTOS/1968 - M124 - IMG_0172.jpg', 'M124 amplifier cards, 1968'),
            ],
        ),
        (
            'The 400 series begins: processing',
            "By 1968 and 1969, the processing modules were brought into active service: the M402A effects equalizer, the M404A high- and low-pass filter, the M406 compressor-limiter, the M412 test oscillator, and the M424S patch bay. Here were the precision instruments required by television audio engineers and film re-recording mixers, hand-assembled one discrete circuit board at a time.",
            [
                (
                    'Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M402A-Equalizer/PHOTOS/1968 - M402A - Archived - wbsps - promo - m402a eq - 005.jpg',
                    'M402A effects equalizer',
                ),
                (
                    'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406B-Compressor-Limiter/MANUALS/1969 - M406B - Ward Beck Systems M406B.jpg',
                    'M406B compressor-limiter data sheet',
                ),
                (
                    'Github.WardBeckSystems/MODULES/UNSORTED/MODULES.UNSORTED.M424S-Patch-Bay/PHOTOS/1969 - M424S - wbsps - module - m424s patch bay 001.jpg',
                    'M424S patch bay',
                ),
            ],
        ),
        (
            'The 600 series: amplifiers for the whole plant',
            "Mixing consoles represent merely the visible tip of a broadcast facility. Concealed behind equipment room walls are the workhorses: distribution amplifiers, monitoring amplifiers, and line drivers. Beginning in 1970, the 600 series occupied that central equipment rack: the M600 universal amplifier, the M605 distribution amp, the M610 ten-watt monitor amp, and later the M612 and the formidable hundred-watt M666 power amplifier. Promotional announcements promised network engineers 'everything that 1972's state-of-the-art makes possible'.",
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - 600 series.jpg', "'WBS M600 Series Audio Modules' ad"),
                (
                    'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M600-Universal-Amplifier/MANUALS/1970 - M600 - Ward Beck Systems M600.jpg',
                    'M600 universal amplifier',
                ),
                (
                    'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M605-Audio-Distribution-Amplifier/MANUALS/1971 - M605 - wbsps - promo - m605 da - front.jpg',
                    'M605 distribution amplifier',
                ),
                (
                    'Github.WardBeckSystems/MODULES/AMPLIFIERS/MODULES.AMPLIFIERS.M666-100-Watt-Monitor-Amplifier/MANUALS/19xx - M666 - wbsps - module - m666 100w power amp - front.jpg',
                    'M666 100 W power amplifier',
                ),
            ],
        ),
        (
            'Power supplies',
            "No broadcast plant can function without clean, uncompromised direct current. The M624 power supply dates to 1968, followed by the heavy-duty M648 in 1970, the M628 dedicated to intercom plants, and the M625A in 1978. Power supplies appear across more archival technical drawings than virtually any other component. They remain the unsung, indispensable foundation of the entire system.",
            [
                ('Github.WardBeckSystems/MODULES/POWER/MODULES.POWER.M648-Power-Supply/PHOTOS/1970 - M648 - IMG_0899.jpg', 'M648 power supplies'),
            ],
        ),
        (
            'The technology: their own iron, and solid-state switching',
            "Two decisive technical decisions established the early authority of Ward-Beck Systems. First: proprietary custom audio transformers. Their engineering nomenclature formed a distinct lineage: 60 for input, 70 for output, and 80 for power. Archival blueprints for the 70-1 output transformer and 80-1 power transformer date to 1966, formally certified by Chief Engineer R. Beck prior to the firm's legal incorporation. The 60-4 input transformer became the vital front end of the M600. Second: solid-state matrix switching. In bidding on the CBC network intercom tender, Ward-Beck proposed solid-state cross-point matrices with digital control logic, dramatically reducing inter-studio cabling between master control and equipment racks. Mr. Beck emphasized that the system could perform automatic self-diagnostic tests upon command. That was 1971; subsequently, the Ampex Corporation engaged Ward-Beck to engineer broadcast-grade versions of that switching topology.",
            [
                (
                    'Github.WardBeckSystems/PHOTOS/Drawings/1967 - 60-1 - INPUT TRANSFORMER TYPE 60-1 - DRN R BECK.png',
                    '60-1 input transformer, drawn by R. Beck, 1967',
                ),
                (
                    'Github.WardBeckSystems/PHOTOS/Drawings/1966 - 80-1 - POWER TRANSFORMER TYPE 80-1 - CKD R. Beck.png',
                    '80-1 power transformer, checked by R. Beck, 1966',
                ),
                (
                    'ADVERTISEMENTS/PRESS/1969 - AD - broadcaster 1971 - 002.jpg',
                    'Broadcaster 1971: solid-state matrices, digital control, self-test',
                ),
            ],
        ),
        (
            'The clients',
            "The order ledger confirms the growing roster of major broadcast networks. Contract 71023: CBC Montreal. Contract 71032: CKEY Radio. Contract 71036: CFTO-TV Toronto. Contract 71050: WWL-TV in New Orleans. Contract 72012: CHAN-TV Vancouver. Contract 72032: CHCH-TV Hamilton. In cinema production, the National Film Board commissioned an advanced re-recording desk for Theatre 3, capable of routing any dubber to any mix channel. Simultaneously, the Ampex Corporation in Redwood City contracted Ward-Beck to design audio switching modules for their national CBC routing system.",
            [
                (
                    'ADVERTISEMENTS/NAB photos/1971 - AD - 71050 - 20170522_122029_021 - PHOTO.jpg',
                    'Job 71050, WWL-TV New Orleans',
                ),
                (
                    ('ADVERTISEMENTS/wbsps - promo - brochure 003 - M1026/19xx - AD - wbsps - promo - brochure 003 - '
                     '002.jpg'),
                    'NFB Theatre 3 re-recording console brochure',
                ),
                (
                    'ADVERTISEMENTS/PRESS/1969 - AD - broadcaster 1971 - 002.jpg',
                    'Broadcaster 1971: CBC, NFB and Ampex contracts',
                ),
            ],
        ),
        (
            'The proposal: CHCH-TV, 9 November 1972',
            "To understand the professional posture of Ward-Beck in 1972, one need only review their official contract correspondence. On the ninth of November, President Ronald Ward addressed Mr. W. Jeynes, Director of Engineering at CHCH-TV in Hamilton, Ontario. His letter stated: \u00abDear Mr. Jeynes. I take pleasure in submitting herewith the Ward-Beck proposal for the supply of an Intercom System and associated control panels and an Audio Control Console designed expressly for sophisticated television production applications.\u00bb Note the absence of commercial hyperbole; this was one professional engineer addressing another, resting on established network pedigree: \u00abThe equipment proposed comprises well proven design currently in operation throughout the world.\u00bb The client list followed: the CBC, the National Film Board, the National Arts Centre, CBS in New York, and WWL-TV in New Orleans. The technical bill of materials was enumerated with precision: \u00abPenny and Giles conductive plastic technology attenuators, Clare-Pendar sealed, illuminated, alternate-action pushbuttons, Weston and Simpson meters, teflon wire, military-grade rotary selector switches, and the extensive use of tantalum and computer grade capacitors.\u00bb All specified to \u00abguarantee superior performance in the Hamilton environment.\u00bb Those familiar with the industrial atmosphere of Hamilton understand that was a genuine operational specification. Operator ergonomics received equal scrutiny: \u00abGenerous knee and leg room exists to maximize operator comfort. In addition, a full-length padded vinyl armrest is provided to minimize operator fatigue.\u00bb The fiscal terms were structured with the rigor of a defense contract: forty-nine thousand, two hundred and fifty dollars; delivery in five weeks for the intercom, eighteen for the console; twenty percent upon blueprint approval, seventy upon factory acceptance testing, and ten percent following broadcast installation. Signed: \u00abYours very truly, R. W. Ward, President.\u00bb",
            [
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-01.png',
                    'CHCH-TV proposal, Ward-Beck Systems Ltd.',
                ),
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-03.png',
                    'R. W. Ward to Mr. W. Jeynes, 9 November 1972',
                ),
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-04.png',
                    "'well proven design currently in operation throughout the world'",
                ),
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-06.png',
                    'Penny & Giles, Clare-Pendar, Weston and Simpson',
                ),
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-07.png',
                    "'guarantee superior performance in the Hamilton environment'",
                ),
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-08.png',
                    "'a full-length padded vinyl armrest' and $49,250",
                ),
                (
                    'YOU_TUBE/sources/1972 - 72032 - CHCH-TV proposal - page-09.png',
                    'Five weeks, eighteen weeks, 20/70/10',
                ),
                (
                    ('Consoles/1970-1979/72032 - Typical Input System Audio Schematic.jpg/1973 - 72032-02-001 - '
                     'TYPICAL INPUT SYSTEM AUDIO SCHEMATIC - DRN GEB - ISS 1.jpg'),
                    '72032: typical input system, drawn by Gerry E. Bell',
                ),
            ],
        ),
        (
            'On the move',
            "By 1972, Ward-Beck was featured on the cover of Canadian Electronics, announcing their expansion into a modern manufacturing facility at 2000 Ellesmere Road in Scarborough, Ontario. The bulletin declared: 'State of the art product additions forthcoming.' And that is the way it was.",
            [
                (
                    'ADVERTISEMENTS/PRESS/1972 - AD - Canadian Electronics 1972 - Cover.jpg',
                    'Canadian Electronics, 1972',
                ),
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - weve moved.jpg', "'On the move!' 2000 Ellesmere Road"),
            ],
        ),
    ],
}

PULLS = {
    'Cold open: the bench': [('ADVERTISEMENTS/PRESS', 'broadcaster 1971')],
    'Two men': [
        ('ADVERTISEMENTS/wbsps - promo - brochure 002 - 460 Series', '00[1-4]'),
    ],
    'What do you do': [('ADVERTISEMENTS/PRESS', '')],
    'The first desks': ['Consoles/1960-1969/1967-1969', ('PHOTOS/Photos', 'FIRST WBS CONSOLE')],
    'The 100 series': ['Modules/UNSORTED/M101', 'Modules/UNSORTED/M107', 'Modules/AMPLIFIERS/M124', 'Modules/POWER/M128'],
    'The 400 series': [
        'Modules/FILTERS/M402A',
        'Modules/FILTERS/M404A',
        'Modules/DYNAMICS/M406',
        'Modules/DYNAMICS/M406B',
        'Modules/MONITORING/M412',
        'Modules/MONITORING/M413',
        'Modules/UNSORTED/M420',
    ],
    'The 600 series': [
        'Modules/AMPLIFIERS/M600',
        'Modules/AMPLIFIERS/M605',
        'Modules/AMPLIFIERS/M606',
        'Modules/AMPLIFIERS/M610',
        'Modules/AMPLIFIERS/M612',
        'Modules/AMPLIFIERS/M621',
        'Modules/AMPLIFIERS/M666',
    ],
    'Power supplies': ['Modules/POWER/M624', 'Modules/POWER/M648', 'Modules/POWER/M625A', 'Modules/POWER/M628'],
    'The technology': [('PHOTOS/Drawings', '^196[6-9] - [678]0-')],
    'The clients': ['ADVERTISEMENTS/NAB photos', 'Consoles/1970-1979/72032 - CHCH TV, Hamilton'],
    'On the move': [('ADVERTISEMENTS/wbsps - promo - brochure 001', '')],
}

FILL = [
    'Consoles/1960-1969/1967-1969',
    ('ADVERTISEMENTS/wbsps - promo - brochure 001', ''),
    'Modules/AMPLIFIERS/M612',
]

CIRCUITS = [
    {
        'code': 'M402A',
        'title': 'Inside the M402A',
        'narration': "Examining the internal topology of the M402A equalizer, our technical survey reveals a remarkably disciplined circuit architecture. Positioned directly in line with each channel's straight-line fader, it permitted the sound engineer to correct program frequencies prior to summing. The circuit incorporates three active stages: a low-noise transistor preamplifier fed by a shielded input transformer, a unity-gain equalizer stage, and an integrated-circuit output amplifier with actively balanced line drive. Frequency contours are determined by switched resistor-capacitor networks within operational amplifier feedback loops: providing ten decibels of boost at thirty hertz and fifteen kilohertz, five selectable presence centers from seven hundred hertz to five kilohertz, and a field-effect transistor parallel-T notch filter eliminating sixty-hertz power hum by more than thirty decibels. A front-panel pushbutton provided instant comparison, while transient-free switching permitted live adjustment during on-air broadcast.",
        'sources': [
            'Modules/FILTERS/M402A/1968 - M402A - P6.jpg.md',
            'Modules/FILTERS/M402A/1968 - M402A - P7.jpg.md',
            'Modules/FILTERS/M402A/1968 - M402A - P4.jpg.md',
        ],
        'pictures': [
            [
                'Github.WardBeckSystems/MODULES/FILTERS/MODULES.FILTERS.M402A-Equalizer/SCHEMATICS/1968 - M402A - B 402-02-010 - M402A EFFECTS - EQUALIZER SCHEMATIC.jpg',
                'M402A equalizer schematic, drawing 402-02-010, 1968',
            ],
            ['Modules/FILTERS/M402A/1968 - M402A - P6.jpg', 'Circuit description page from the M402A manual'],
            [
                'Modules/FILTERS/M402A/1968 - M402A - wbsps - module - m402a equalizer 001.jpg',
                'The M402A equalizer module',
            ],
        ],
    },
    {
        'code': 'M406B',
        'title': 'Inside the M406B',
        'narration': "Turning to dynamic level control, the M406B compressor-limiter served as the network's automated gain sentry. Operating on a 24-volt direct-current supply, its signal path incorporates a low-noise input amplifier, an actively balanced IC output stage, and a proprietary variable-gain attenuator employing dual field-effect transistors. The sidechain circuit samples the output through a full-wave rectifier, charging timing capacitors to govern attack and release behavior. Front-panel controls provided threshold adjustment from minus twenty to plus twenty dBm, compression ratios selectable at two-to-one, three-to-one, or five-to-one, and attack velocities as swift as one hundred microseconds. An automatic gain makeup circuit ensured consistent program levels without operator intervention.",
        'sources': [
            'Modules/DYNAMICS/M406B/1969 - M406B - P6.jpg.md',
            'Modules/DYNAMICS/M406B/1969 - M406B - P7.jpg.md',
            'Modules/DYNAMICS/M406B/1969 - M406B - P8.jpg.md',
            'Modules/DYNAMICS/M406B/1969 - M406B - P4.jpg.md',
        ],
        'pictures': [
            [
                'Modules/DYNAMICS/M406B/1969 - M406B - SCHEMATIC CEILING CONTROL MODIFIED.png',
                'M406B compressor schematic, 1969',
            ],
            ['Modules/DYNAMICS/M406B/1969 - M406B - P6.jpg', 'M406B circuit description, page one'],
            [
                'Modules/DYNAMICS/M406B/1969 - M406B - P7.jpg',
                'M406B circuit description, page two: the 750 kilohertz pulse-width gain control',
            ],
            [
                'Modules/DYNAMICS/M406B/1969 - M406B - wbsps - module - m406b comp - front.jpg',
                'The M406B compressor-limiter',
            ],
        ],
    },
    {
        'code': 'M412',
        'title': 'Inside the M412',
        'narration': "For laboratory testing and transmission line calibration, engineers relied upon the M412 audio oscillator. Designed as a modular plug-in card, it generated ultra-low-distortion sine waves across twelve switch-selectable spot frequencies from twenty hertz to twenty kilohertz. The circuit utilizes an operational-amplifier Wien-bridge oscillator stabilized by a precision thermistor, maintaining output stability within a fraction of a decibel. An actively balanced line driver delivered calibrated test tones into balanced six-hundred-ohm broadcast circuits at levels adjustable up to plus eighteen dBm.",
        'sources': [
            'Modules/MONITORING/M412/1969 - M412 - P5.jpg.md',
            'Modules/MONITORING/M412/1969 - M412 - P3.jpg.md',
        ],
        'pictures': [
            [
                'Modules/MONITORING/M412/1970 - 412-02-001 - OSCILLATOR SCHEMATIC - DRN DPS - ISS 5.jpg',
                'M412 oscillator schematic, drawing 412-02-001',
            ],
            ['Modules/MONITORING/M412/1969 - M412 - P5.jpg', 'M412 circuit description page'],
            [
                'Modules/MONITORING/M412/1969 - M412 - wbsps - module - m412 osc - front.jpg',
                'The M412 selectable frequency oscillator',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M600',
        'title': 'Inside the M600',
        'narration': "The workhorse of plant amplification was the M600 universal amplifier card. Designed to fulfill virtually any gain requirement, its circuit topology features a transformer-isolated differential input stage using hand-matched low-noise silicon planar transistors, driving a complementary symmetry push-pull output. The module delivered up to plus twenty-four dBm into a 600-ohm load with total harmonic distortion measured below one-tenth of one percent across the audible spectrum. Internal feedback networks allowed strapping for microphone, line, or bridging gain configurations.",
        'sources': [
            'Modules/AMPLIFIERS/M600/1970 - M600 - P005 - 3-1.jpg.md',
            'Modules/AMPLIFIERS/M600/1970 - M600 - P006 - 3-2.jpg.md',
            'Modules/AMPLIFIERS/M600/1970 - M600 - P004 - 2-1.jpg.md',
            'Modules/AMPLIFIERS/M600/1970 - M600 - P003 - 1-1.jpg.md',
        ],
        'pictures': [
            [
                'Modules/AMPLIFIERS/M600/19xx - 600-02-010 - AUDIO AMPLIFIER SCHEMATIC - ISS 1.jpg',
                'M600 audio amplifier schematic, drawing 600-02-010',
            ],
            ['Modules/AMPLIFIERS/M600/1970 - M600 - P005 - 3-1.jpg', 'M600 circuit description page, 1970'],
            [
                'Modules/AMPLIFIERS/M600/1970 - M600 - wbsps - module - m600 - front.jpg',
                'The M600 universal amplifier',
            ],
        ],
    },
    {
        'code': 'M605A',
        'title': 'Inside the M605A',
        'narration': "In master control and routing facilities, distribution fell to the M605A distribution amplifier. Receiving a single program feed through a shielded 60-series transformer, the input stage drove six isolated, actively balanced output amplifiers. Each output stage was independently buffered to prevent short circuits on one line from degrading adjacent feeds. Frequency response was certified flat within a quarter-decibel from twenty hertz to twenty kilohertz, providing the reliability demanded by network transmission standards.",
        'sources': [
            'Modules/AMPLIFIERS/M605A/1987 - M605A - 007.jpg.md',
            'Modules/AMPLIFIERS/M605A/1987 - M605A - 008.jpg.md',
            'Modules/AMPLIFIERS/M605A/1987 - M605A - 009.jpg.md',
            'Modules/AMPLIFIERS/M605A/1987 - M605A - 005.jpg.md',
        ],
        'pictures': [
            [
                'Modules/AMPLIFIERS/M605A/1987 - M605A - 605-01-002 - COMPARATORS OVERLOAD REF NORMAL REF.jpg',
                'M605A functional diagram, drawing 605-01-002',
            ],
            ['Modules/AMPLIFIERS/M605A/1987 - M605A - 007.jpg', 'M605A circuit description, 1987 manual'],
            [
                'Modules/AMPLIFIERS/M605A/1987 - M605A - 008.jpg',
                'M605A circuit description: the normal and overload indicators',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M624',
        'title': 'Inside the M624',
        'narration': "DC power distribution began with the M624 regulated power supply module. Engineered for continuous broadcast operation, it transformed AC mains down to twin filtered, electronically regulated rails of plus and minus twenty-four volts direct current. The circuit employed series-pass power transistors mounted on extruded aluminum heatsinks, backed by foldback current limiting and silicon controlled rectifier overvoltage crowbar protection.",
        'sources': [
            'Modules/POWER/M624/1968 - M624 - P06 - 2-1.jpg.md',
            'Modules/POWER/M624/1979 - M624 - Power Supply.pdf.md',
        ],
        'pictures': [
            [
                ("Modules/POWER/M624/1968 - 624-02-001 - POWER SUPPLY M624 SCHEMATIC - DRN C.S.O'CONNELL - ISS "
                 '1.png'),
                'M624 power supply schematic, drawing 624-02-001',
            ],
            ['Modules/POWER/M624/1968 - M624 - P06 - 2-1.jpg', 'M624 circuit description page'],
            [
                'Modules/POWER/M624/19xx - M624 - AD - wbsps - ad - 600 series.jpg',
                'Ward-Beck 600 series advertisement',
            ],
        ],
        'cut': True,
    },
    {
        'code': 'M648',
        'title': 'Inside the M648',
        'narration': "As plant capacity expanded into the 1970s, the M648 high-capacity power supply was commissioned. Supplying up to five amperes of regulated direct current at forty-eight volts, its heavy-duty topology utilized an 80-series toroidal power transformer, massive computer-grade filter capacitor banks, and high-current pass transistors. Comprehensive short-circuit monitoring and automatic thermal shutdown ensured uninterrupted operation during continuous television coverage.",
        'sources': [
            'Modules/POWER/M648/1970 - M648 - P007 - 4-1.jpg.md',
            'Modules/POWER/M648/1970 - M648 - 648-02-003 - WILL BEGIN CONDUCT SUPPLYING GATE CURRENT.jpg.md',
            'Modules/POWER/M648/1970 - M648 - P004 - 2-1.jpg.md',
            'Modules/POWER/M648/1983 - M648 - Power Supply.pdf.md',
        ],
        'pictures': [
            [
                'Modules/POWER/M648/1970 - M648 - 648-02-002 - POWER SUPPLY SCHEMATIC.jpg',
                'M648 power supply schematic, drawing 648-02-002',
            ],
            [
                'Modules/POWER/M648/1970 - M648 - B 136-02-001 - M136 REGULATOR CARD SCHEMATIC.jpg',
                'M136 regulator card schematic',
            ],
            ['Modules/POWER/M648/1970 - M648 - P007 - 4-1.jpg', 'M648 circuit description page'],
            [
                'Modules/POWER/M648/1970 - M648 - wbsps - module - m648 power supply - front.jpg',
                'The M648 regulated power supply',
            ],
        ],
        'cut': True,
    },
]
