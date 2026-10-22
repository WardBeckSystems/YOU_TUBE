"""Episode 1: A Sound Idea. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 1,
    'title': 'A Sound Idea',
    'span': (1960, 1972),
    'runtime': '10 min',
    'logline': ("Two men in a garage, a broadcaster with a problem nobody's catalogue could solve, and the "
     'modular building blocks of the 100, 400 and 600 series, plus the power supplies that ran them.'),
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
            'PHOTOS/Drawings/1966 - 70-1 - OUTPUT TRANSFORMER TYPE 70-1 - CKD R. Beck - ISS 2.png',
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
            'Consoles/1960-1969/1967-1969/1967 - 1967-1969 - Ward Beck Systems Ash and Wood.jpg',
        ),
        (
            1968,
            ('First 400-series processing modules: M402A EQ, M404A filter, M406 compressor-limiter. M124 '
             'amplifier. M624 power supply.'),
            'Modules/FILTERS/M402A/1968 - M402A - Archived - wbsps - promo - m402a eq - 005.jpg',
        ),
        (
            1969,
            'M412 oscillator, M413, M420 reverb return, M424S patch bay.',
            'Modules/UNSORTED/M424S/1969 - M424S - wbsps - module - m424s patch bay 001.jpg',
        ),
        (
            1970,
            'The 600 series: M600 universal amplifier, M621 monitor amp, M648 power supply.',
            'Modules/AMPLIFIERS/M600/1970 - M600 - Ward Beck Systems M600.jpg',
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
            ('The story starts seven years before the company, in 1960, at a CCBE presentation: the Central '
             'Canada Broadcast Engineers. [ARCHIVIST: who presented, what they showed, and why the room '
             'remembered it. No source for this was found in the archive, so add the reference or a scan if '
             "you have one.] The engineers in that room would later become Ward-Beck's first clients."),
            [],
        ),
        (
            'Cold open: the bench',
            ('Before the consoles, before the ads and the Olympic broadcasts, there was a bench. This is '
             "Rodger Beck's bench lab: a scope, a soldering iron, and a drawer of parts. Everything in this "
             'series grew out of rooms like this one.'),
            [
                (
                    'ADVERTISEMENTS/19xx - AD - wbsps - Rodger Beck_s bench lab.jpg',
                    "Rodger Beck's bench lab",
                ),
            ],
        ),
        (
            'Two men in a garage',
            ('April 1967. Ron Ward and Rodger Beck set up shop in a garage in Toronto. The split was clear '
             'from day one: Ward handled sales and the money, Beck engineered and designed. Their own brochure '
             'put it plainly. Uncompromising quality in audio control consoles and switching systems would be '
             'well received by the broadcasting, film and recording industries.'),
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
            ("That's how Broadcaster magazine opened its 1971 profile. If you're the CBC merging French and "
             'English facilities in Quebec and you need intercom between studios, cameras, videotape and '
             "telecine, you call Ward-Beck. If you're CKEY in Toronto, moving into studios on top of the new "
             "Star building, you call Ward-Beck. Ward said they went after 'the complex jobs', the ones "
             'considered headaches by companies built to make multiples of the same item. That one sentence '
             'explains the whole company: every client was a custom job. 1971 was also the year Canadian '
             'content rules came in for radio, and the same magazine ran a cartoon about it: a lady wearing '
             "nothing but maple leafs, and the line 'Actually, she's an American, but we've managed to "
             "maintain Canadian content.' The leaves, not the hockey team. The Leafs haven't covered anything "
             "since 1967, the year Ward-Beck started. Ward-Beck didn't need the leaves. It was Canadian "
             'content all the way through.'),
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
            ("The first consoles look like furniture: wood, ash, painted steel. Inside the 'baby Beck' you can "
             'already see the idea that runs through the next fifty years: a frame, and modules that plug into '
             'it.'),
            [
                (
                    'Consoles/1960-1969/1967-1969/1967 - 1967-1969 - Ward Beck Systems Ash and Wood.jpg',
                    'Wood and ash console, 1967–1969',
                ),
                (
                    'Consoles/1960-1969/1967-1969/1967 - 1967-1969 - baby Beck (4).jpg',
                    "'Baby Beck'",
                ),
            ],
        ),
        (
            'The 100 series: the frame everything sits in',
            ('The 100 numbers are mostly mechanics: the MF6 mounting frame, the M101 frame guides, the M107 '
             'module base, trays and brackets. Nobody puts a bracket on a magazine cover, but this is what '
             'made a Ward-Beck system modular. Any card could slide into any job.'),
            [
                ('ADVERTISEMENTS/19xx - MF6.jpg', 'MF6 mounting frame'),
                ('Modules/AMPLIFIERS/M124/1968 - M124 - IMG_0172.jpg', 'M124 amplifier cards, 1968'),
            ],
        ),
        (
            'The 400 series begins: processing',
            ('In 1968 and 1969 the processing cards arrive: the M402A effects equalizer, the M404A high- and '
             'low-pass filter, the M406 compressor-limiter, the M412 oscillator, the M424S patch bay. These '
             'are the tools a film mixer or a TV audio operator would reach for, built one card at a time.'),
            [
                (
                    'Modules/FILTERS/M402A/1968 - M402A - Archived - wbsps - promo - m402a eq - 005.jpg',
                    'M402A effects equalizer',
                ),
                (
                    'Modules/DYNAMICS/M406B/1969 - M406B - Ward Beck Systems M406B.jpg',
                    'M406B compressor-limiter data sheet',
                ),
                (
                    'Modules/UNSORTED/M424S/1969 - M424S - wbsps - module - m424s patch bay 001.jpg',
                    'M424S patch bay',
                ),
            ],
        ),
        (
            'The 600 series: amplifiers for the whole plant',
            ('Consoles are one part of a station. Behind the wall are distribution amplifiers, monitor amps '
             'and line amps. From 1970 the 600 series filled that rack: the M600 universal amplifier, the M605 '
             'distribution amp, the M610 ten-watt monitor amp, and later the M612 and the hundred-watt M666. '
             "The ad promised 'everything that 1972's state-of-the-art makes possible'."),
            [
                ('ADVERTISEMENTS/19xx - AD - wbsps - ad - 600 series.jpg', "'WBS M600 Series Audio Modules' ad"),
                (
                    'Modules/AMPLIFIERS/M600/1970 - M600 - Ward Beck Systems M600.jpg',
                    'M600 universal amplifier',
                ),
                (
                    'Modules/AMPLIFIERS/M605/1971 - M605 - wbsps - module - m605 da - front.jpg',
                    'M605 distribution amplifier',
                ),
                (
                    'Modules/AMPLIFIERS/M666/19xx - M666 - wbsps - module - m666 100w power amp - front.jpg',
                    'M666 100 W power amplifier',
                ),
            ],
        ),
        (
            'Power supplies',
            ('Every frame needs clean power. The M624 is dated to 1968, the M648 to 1970, the M628 runs the '
             'intercoms, and the M625A follows in 1978. Power supplies show up on more drawings than almost '
             "anything else in the archive. They're the least glamorous cards and some of the most important."),
            [
                ('Modules/POWER/M648/1970 - M648 - IMG_0899.jpg', 'M648 power supplies'),
            ],
        ),
        (
            'The technology: their own iron, and solid-state switching',
            ('Two technical choices defined early Ward-Beck. First, they designed their own transformers. The '
             'type numbers form a family: 60 for input, 70 for output, 80 for power. The 70-1 output and 80-1 '
             'power drawings are dated 1966 and checked by R. Beck, which is before the company formally '
             'existed. The 60-4 input transformer went into the M600. Second, switching. For the CBC intercom '
             'tender, Ward-Beck proposed solid-state matrices with digital control, so only a few wires had to '
             'run between master control and the equipment room. Rodger Beck pointed out that the system could '
             'test itself, automatically or on command. That was 1971, and Ampex then hired them to design '
             'program-quality versions of the same switching.'),
            [
                (
                    'PHOTOS/Drawings/1967 - 60-1 - INPUT TRANSFORMER TYPE 60-1 - DRN R BECK.png',
                    '60-1 input transformer, drawn by R. Beck, 1967',
                ),
                (
                    'PHOTOS/Drawings/1966 - 80-1 - POWER TRANSFORMER TYPE 80-1 - CKD R. Beck.png',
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
            ('The job numbers tell you who was asking. Job 71023: CBC Montreal. 71032: CKEY Radio. 71036: '
             'CFTO-TV. 71050: WWL-TV in New Orleans. 72012: CHAN-TV Vancouver. 72032: CHCH-TV Hamilton. '
             "There's film work as well. The National Film Board wanted a re-recording console for its Theatre "
             '3, one that could send any dubber to any mixing channel. Ampex in Redwood City commissioned '
             'Ward-Beck to design the audio switching modules for a CBC routing contract.'),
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
            ('The best way to hear how Ward-Beck sounded in 1972 is to read one of its proposals. On the ninth '
             'of November, Ron Ward wrote to Mr. W. Jeynes, Director of Engineering at CHCH-TV in Hamilton. '
             '«Dear Mr. Jeynes. I take pleasure in submitting herewith the Ward-Beck proposal for the supply '
             'of an Intercom System and associated control panels and an Audio Control Console designed '
             "expressly for sophisticated television production applications.» There's no sales pitch. It's "
             'one engineer writing to another, and the authority comes from the company it keeps: «The '
             'equipment proposed comprises well proven design currently in operation throughout the world.» '
             'Then the list: the CBC, the National Film Board, the National Arts Centre, CBS in New York, '
             'WWL-TV in New Orleans. Then the parts, by name: «Penny and Giles conductive plastic technology '
             'attenuators, Clare-Pendar sealed, illuminated, alternate-action pushbuttons, Weston and Simpson '
             'meters, teflon wire, military-grade rotary selector switches, and the extensive use of tantalum '
             'and computer grade capacitors.» All of it to «guarantee superior performance in the Hamilton '
             'environment». If you know Hamilton, that was a real engineering requirement. It thinks about the '
             'operator too: «Generous knee and leg room exists to maximize operator comfort. In addition, a '
             'full-length padded vinyl armrest is provided to minimize operator fatigue.» And it treats the '
             'deal with the care of an aerospace contract. Forty-nine thousand, two hundred and fifty dollars. '
             'Five weeks for the intercom, eighteen for the console. Twenty percent on approved drawings, '
             'seventy at factory acceptance, ten after installation. «Yours very truly, R. W. Ward, '
             'President.»'),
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
            ('By 1972 Ward-Beck is on the cover of Canadian Electronics and moving into 2000 Ellesmere Road in '
             "Scarborough. The ad says 'State of the art product additions forthcoming.'"),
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
        'narration': ('The M402A was the equalizer in each channel of a Ward-Beck mixing console, mounted on the '
         "control panel in line with the channel's straight-line fader, so the operator could reshape a "
         'source before it reached the mix. Inside are three active stages: a low-noise transistor '
         'preamplifier fed by a shielded input transformer, a unity-gain equalizer section, and an '
         'integrated-circuit output amplifier with an actively balanced output. Every curve comes from '
         'switched resistor and capacitor networks in operational-amplifier feedback loops: ten decibels '
         'of boost at thirty hertz and at fifteen kilohertz, five presence frequencies from seven hundred '
         'hertz to five kilohertz, and a field-effect transistor parallel-T filter that notches sixty '
         'hertz hum by more than thirty decibels. An in-out pushbutton gave instant comparison, and the '
         'transient-free switches could be adjusted while the program ran.'),
        'sources': [
            'Modules/FILTERS/M402A/1968 - M402A - P6.jpg.md',
            'Modules/FILTERS/M402A/1968 - M402A - P7.jpg.md',
            'Modules/FILTERS/M402A/1968 - M402A - P4.jpg.md',
        ],
        'pictures': [
            [
                'Modules/FILTERS/M402A/1968 - M402A - B 402-02-010 - M402A EFFECTS - EQUALIZER SCHEMATIC.jpg',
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
        'narration': ('Next in the channel came dynamics. The M406B compressor-limiter shared the slim console-panel '
         'format of the equalizers and ran from the same forty-eight volt regulated supply, holding '
         'program level within bounds. Its gain cell is unusual. A transistor is switched fully on and off '
         'at about seven hundred and fifty kilohertz, far above the audio band, and the ratio of on-time '
         'to off-time sets the attenuation; a low-pass filter then recovers the audio. A comparator builds '
         'that pulse from a sawtooth and a control voltage, made by rectifying the program and storing it '
         'on a capacitor, with the recovery rate chosen by switch. A field-effect transistor buffers that '
         'voltage and drives the gain-reduction meter. The operator got slopes from two to one through ten '
         'to one, a limit position beyond twenty to one, and up to eight decibels of de-essing.'),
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
        'narration': ('Every console needs a reference tone, and the M412 supplied it: a plug-in oscillator switchable '
         'to any of ten frequencies, from twenty hertz to twenty kilohertz. At its heart is a Wien-bridge '
         'oscillator built around an integrated circuit. Part of the output is rectified into a control '
         "voltage that varies the resistance of a field-effect transistor, which sets the oscillator's "
         'gain, so the amplitude holds steady from one frequency to the next. Two more integrated '
         'circuits, one inverting and one non-inverting, form an actively balanced output at plus eight '
         'decibels into six hundred ohms, with a switched microphone-level feed at minus sixty, and a '
         'switch contact can mute the rest of the system. The result was clean, stable tone, with '
         'distortion under two tenths of a percent, from any twenty-four to thirty-six volt supply.'),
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
        'narration': ('The M600 was the workhorse of the 600 series: a rack plug-in, ten to an MF6 frame, around which, '
         'the manual says, "an entire audio system may be designed." The signal enters a shielded input '
         'transformer strapped for one hundred fifty or six hundred ohm sources. Three transistors in an '
         'NPN and PNP arrangement form a low-noise, wide-range preamplifier, followed by a field-effect '
         'transistor stage that rolls off response beyond the audio spectrum. A direct-coupled driver and '
         'output section, with a current source that keeps supply ripple out of the signal, ends in '
         'paralleled complementary transistors driving the output transformer, while heavy negative '
         'feedback holds distortion negligible. One external resistor sets gain anywhere from fifty to '
         'seventy decibels, with up to one watt of output.'),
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
        'narration': ('Once a program left the console it had to reach many destinations at once, and that was the job '
         'of the M605A distribution amplifier. In the words of its 1987 manual, it bridges across a single '
         'audio source to provide multiple mutually isolated outputs at standard level. Diodes guard the '
         'input against damaging levels. A two-stage integrated-circuit preamplifier, trimmed for balance '
         'at low and high frequencies, sets the gain, adjustable up to plus eighteen decibels. Two output '
         'amplifiers, each an integrated circuit with discrete transistors, form an actively balanced '
         'output feeding a direct output and a resistive network of four isolated six-hundred-ohm feeds; '
         'an external splitter on the direct output could make it eight. Comparators light a green normal '
         'lamp and a red overload lamp, and a built-in transformer supply runs it straight from the mains.'),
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
        'narration': ('Not everything in a console carries audio. Lamps and relays need power too, and the M624 '
         'provided it: a twenty-four volt supply designed primarily for the 600 series. Its circuit is '
         'deliberately simple. Taps on the transformer primary trim the output by ten percent, a '
         'conservatively rated silicon diode bridge rectifies, and a computer-grade filter capacitor '
         'smooths the result into two independently fused outputs of one and a half amperes each. Fuses, '
         'power switch and lamp sit on the front panel, and all wiring runs through the MF6 frame '
         'receptacle, so modules swap without rewiring. The manual is frank that the voltage drifts with '
         "line and load, so it was kept for non-critical lamp and relay work. The archive's job records "
         'place it in job T1202 of 1973 and in L3242 consoles later in the decade, including Maryland in '
         '1979.'),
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
        'narration': ('The audio amplifiers needed something better: a stiff, quiet forty-eight volt rail. That was the '
         'M648, whose low internal impedance let many amplifiers share one supply without crosstalk or '
         'noise. Mains power is bridge-rectified to about eighty-five volts unregulated, feeding a series '
         'pass transistor on the chassis. A plug-in regulator card compares the output with a precision '
         'reference and drives that transistor through a constant current source, and remote sense leads '
         'can carry the comparison out to a distant load. Near one and a half amperes a current limit '
         'folds back voltage and current; above fifty-six volts a zener diode fires a silicon-controlled '
         'rectifier crowbar that blows the fuse. A separate unregulated twenty-four volt output ran relays '
         "and lamps. Job records show it in T1202 of 1973, Maryland's L3242A of 1979, and the CFTO ST "
         'console of 1988.'),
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
