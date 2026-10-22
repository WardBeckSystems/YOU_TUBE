"""Episode 4: On Air: The Radio Console. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 4,
    'title': 'On Air: The Radio Console',
    'span': (1971, 2000),
    'runtime': '10 min',
    'logline': ('A radio console is an intercom that mutes signals to a bus. From CKEY in 1971 to the R-series, '
     'R2K and Renaissance MK I–III: the mute bus, the tally, the turrets, the 900-series cards, and a '
     'decade of radio groups and the CBC.'),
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
            ('Modules/MONITORING/M495/1978 - 495-01-001 - STEREO MONITOR MODULE FUNCTIONAL DIAGRAM - DRN MRW - '
             'ISS 1.jpg'),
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
            'Modules/AMPLIFIERS/M8200/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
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
            ("A single tree in a field, and underneath it: 'Legendary design. Legendary quality. Legendary "
             "construction. Affordable by commitment.' The ad sells a console without showing one at full "
             'size. In the nineties the customers were mostly radio stations.'),
            [
                ('ADVERTISEMENTS/19xx - AD - Renaissance.jpg', "'Stands alone' Renaissance-era ad"),
            ],
        ),
        (
            'A radio console is an intercom that mutes to a bus',
            ('This episode is built on one idea: a radio console is an intercom that mutes signals to a bus. '
             'On an intercom a key closes a crosspoint and a voice reaches a destination. On a radio console '
             'the channel ON button does the same thing to the program bus, and in the same moment it has to '
             'mute the speakers in the room with the open microphone, light the tally and reset the timer. The '
             'CHIN Radio drawings for job 900438 show it clearly: alongside the audio functional drawing '
             "there's a separate DC functional drawing, covering only tally, timer reset and mute. The R2K "
             'console manual puts it in one sentence: «Pressing the channel ON button generates timer reset '
             'and mute control.»'),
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
                    'Consoles/1990-1999/R2K/1994 - R2K - ConsoleManual2.pdf',
                    "R2K console manual: 'generates timer reset and mute control'",
                ),
            ],
        ),
        (
            'The mute bus',
            ('Follow the mute through the drawings. Each Renaissance channel can be jumpered onto mute buses '
             "A, B and C, run on +21 volts, and each bus mutes a different room's speakers. When the mute has "
             "to come from outside the console, there's an opto-isolator assembly, drawing 14-295, so another "
             "device's logic never shares a ground with the audio. The control-room and studio monitor modules "
             'receive those mutes. The same idea was already in 1975 in the M495 stereo monitor module from '
             'the console years, with its mute assign.'),
            [
                (
                    ('Consoles/1990-1999/Renaisance/1994 - Renaisance - 14-295-02-001 - OPTO-ISOLATOR ASSEMBLY SCHEMA '
                     'TIC.jpg'),
                    '14-295 opto-isolator assembly: the external mute',
                ),
                (
                    ('Consoles/1990-1999/Renaisance/1994 - Renaisance - 8905-02-001 - CONTROL ROOM MONITOR MODULE '
                     'SCHEMATIC.jpg'),
                    'Control room monitor module',
                ),
                (
                    'Consoles/1990-1999/Renaisance/1994 - Renaisance - 940444-02-022 - STUDIO MONITOR MODULE.jpg',
                    'WBZ studio monitor module',
                ),
                (
                    ('Modules/MONITORING/M495/1978 - 495-01-001 - STEREO MONITOR MODULE FUNCTIONAL DIAGRAM - DRN MRW - '
                     'ISS 1.jpg'),
                    'M495 stereo monitor module, 1978',
                ),
            ],
        ),
        (
            'Turrets: the intercom comes into the studio',
            ("The announcer doesn't sit at the console, so the console's keys come to the announcer: the "
             'turret. CFBK Huntsville ordered an announce turret in 1987, the CBC in Toronto custom announcer '
             'turrets in 1989, Rogers in 1994, and WBZ Boston host and guest turrets for its Renaissance news '
             'studio the same year. A turret is a small intercom panel: talkback, cough and mic-on, all of it '
             'switching or muting something on a bus.'),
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
                ('Consoles/1990-1999/R2K/1994 - R2K - Guest Turret.pdf', 'R2K guest turret'),
            ],
        ),
        (
            'The R-series',
            ('Job 900438, CHIN Radio in Toronto, starts the decade with 86 drawings. The R1400 and R2400 radio '
             'consoles get sales sheets and install guides, and the radio jobs follow: KRSR, WLYF-WMRZ, '
             'CHYM-CKGL, CJMJ-FM, WOWF, Telemedia. Many of them run on the M495 stereo monitor and M498 '
             'selector from the console years. A good card stayed in production.'),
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
            ('Alongside the consoles, a new line of rack products: the 8200 series. The 1989 brochure leads '
             "with the M8200 remote-sensitivity transformerless microphone preamplifier. TVNZ's 'Moving "
             "Pictures' job uses the M8204, and the Glenn Gould Studio uses the M8201."),
            [
                (
                    'Modules/AMPLIFIERS/M8200/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
                    'M8200 brochure, 1989',
                ),
            ],
        ),
        (
            '1994: R2K and Renaissance',
            ('1994 is the busiest year in the archive. The R2K manuals, input modules, guest turrets and '
             'DIP-switch settings all carry that date. The Renaissance comes in three marks. MK I goes up to 8 '
             'inputs, MK II up to 16, with four telco sends for phone-ins, because in radio the callers never '
             "stop, LED VU meters, and monitoring for a control room and two studios. The brochure: 'Choose "
             'from the 8, 16 and 24 channel off-the-shelf models, or have our engineers tailor a console to '
             "your exact specifications.' Custom work was still the selling point."),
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
                    'Consoles/1990-1999/WBS renaisance console/1994 - WBS renaisance console - Picture 4.png',
                    'Renaissance modules, R badge',
                ),
            ],
        ),
        (
            'The 900-series cards',
            ('Renaissance needed its own cards: the M901 inputs, the M905 and M907 to M909, and the M924 power '
             'supply. CKNW in Vancouver (job 940238, 29 drawings) gets a custom M901NW. WBZ Boston (job '
             '940444, 46 drawings) gets M901BY and M901CY inputs and custom control turrets.'),
            [
                (
                    'Consoles/1990-1999/Renaisance/1994 - Renaisance - 940444-02-022 - STUDIO MONITOR MODULE.jpg',
                    'WBZ studio monitor module (940444)',
                ),
                (
                    'Modules/UNSORTED/M924/19xx - M924 - M924B POWER SUPPLY FRONT PANEL.jpg',
                    'M924B power supply front panel',
                ),
            ],
        ),
        (
            'The CBC, coast to coast to coast',
            ('The other big client of the decade is the CBC: Toronto Broadcast Centre, Fredericton, Ottawa, '
             'Regina, Montreal. Then the north: Iqaluit in 1998 and Rankin Inlet in 1999. Some of these jobs '
             'are consoles, but many are intercom and IFB matrices, Minicom systems, utility amplifiers and '
             "turrets. Ward-Beck's first job was CBC intercom, and thirty years later it was still doing CBC "
             'intercom.'),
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
            ('The company that started by designing its own transformers began the nineties by removing one. '
             "The M8200 is described as 'the first of its kind': a transformerless microphone preamp with "
             'remote sensitivity control over a single shielded pair up to 1,000 feet. The brochure claims a '
             'noise floor within 1 dB of the theoretical limit, high RF immunity and high common-mode '
             'rejection, with an actively balanced, low-impedance output. It mounts in the MF-82 frame '
             'alongside the M8205 and M8206 distribution amplifiers. In the radio consoles, the R2K manuals '
             "are full of DIP-switch settings and mode setups, including 'mono force'. These were one standard "
             'console configured per station rather than a new design for each. Renaissance added LED VU '
             'metering and four telco sends with telephone conferencing.'),
            [
                (
                    'Modules/AMPLIFIERS/M8200/1989 - M8200 - DOC - 8200 brochure 1989 a.jpg',
                    "M8200 transformerless preamp: 'the first of its kind'",
                ),
                (
                    'Consoles/1990-1999/R2K/1994 - R2K - DIP SWITCH SETTINGS.docx',
                    'R2K DIP switch settings',
                ),
                (
                    'Consoles/1990-1999/WBS renaisance console/1994 - WBS renaisance console - Picture 7.png',
                    'Renaissance card',
                ),
            ],
        ),
        (
            'Close: MK III',
            ('The decade closes with CBC Grand Falls ordering a custom Renaissance MK II stereo console, and '
             'CKQB-FM a MK III. Next: what happened after 2000.'),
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
        'narration': ('When a microphone opens in a radio studio, the control room speakers have to go quiet. In a '
         'Ward-Beck console, the M495 stereo monitor module is where that happens. An interlocked bank of '
         'push-buttons picks one of five stereo sources from inside the console, and there is a separate '
         'talkback input on the left channel only. A balanced, high impedance preamplifier and a ganged '
         'level control feed a dual booster amplifier. Each channel gets two outputs. One comes straight '
         'from the amplifier. The other runs through the contacts of a muting relay. That relay can be '
         'worked by the mute button, or remotely by a ground closure from the console, and a light glows '
         'while muting is on. The archive lists the M495 on jobs for CHIN Radio, KRSR, WLYF, and CHYM. The '
         'speakers fall silent on command, and an unmuted feed keeps running.'),
        'sources': [
            'Modules/MONITORING/M495/1975 - M495 - Stereo Monitor Module.pdf.md',
            'data/job_modules.csv',
            'data/jobs.csv',
        ],
        'pictures': [
            [
                ('Modules/MONITORING/M495/1978 - 495-01-001 - STEREO MONITOR MODULE FUNCTIONAL DIAGRAM - DRN MRW - '
                 'ISS 1.jpg'),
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
        'narration': ('Behind every mute and every on-air lamp, something has to physically throw a switch. The M201 '
         'relay module does that work. Its manual calls it an audio switcher: two identical relay '
         'circuits, each one choosing between two balanced inputs and sending one to a balanced output. A '
         'fixed loss attenuator can be put into the normally open path, which the manual says suits jobs '
         'like part-muting, where a feed is dimmed instead of cut. The control input floats at about nine '
         'volts and the relay stays at rest. Pull that input to logic zero, near ground, and the relay '
         'energizes. Separate adjustable delays set how fast it pulls in and drops out, and two connector '
         'pins can sink about twenty milliamps to drive an external control or an indicator lamp. The '
         "archive files it with Ward-Beck's S T Series stereo console. One ground closure, and audio is "
         'switched, muted or dimmed, with a lamp to show it.'),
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
        'narration': ('A console push-button only makes contact for a moment, so something has to remember what was '
         'pressed. The M202 logic latch module is that memory. It takes three momentary push-button inputs '
         'and latches the one that was pressed, so only one of its three outputs is ever latched at a '
         'time. It behaves like a bank of interlocking switches, where pressing one releases the other '
         'two. A fourth input has an alternate action latch: press once for on, again for off. Each input '
         'has a resistor and capacitor network against switch bounce, followed by a Schmitt trigger. A '
         'decoder sends out a short clearing pulse so the old latch drops before the new one sets. Each '
         "output transistor can sink current, in the manual's words, for control or tally purposes, and "
         'every latch starts in the off state at power up. The archive places it in the S T Series stereo '
         'console. The console now has a reliable memory for selection and tally.'),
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
        'narration': ('Not every Ward-Beck meter sat in a console. The M445 extended range meter monitor was made to '
         'check plant audio levels. Docked in its rack frame, it was a confidence monitoring system with '
         'its own stereo speakers. Pulled out, it was a portable meter running on batteries. A '
         'microcontroller reads a rotary encoder and sets the reference level, which a liquid crystal '
         'display shows. To cover sensitivities from minus sixty to plus thirty decibels, the meter '
         'switches between three input stages: an instrumentation amplifier, a unity gain stage, and a '
         'loss stage. A stereo digital volume control changes level only where the audio crosses zero, '
         'which removes the zipper effect. A sum and difference mode checks stereo phase, and a '
         'seventy-five hertz filter can be switched in to remove hum. The result was one instrument for '
         'the rack and the field, with batteries that charged whenever it was docked.'),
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
        'narration': ('Every on-air voice starts as a tiny signal from a microphone. The M8200 is the transformerless '
         'preamplifier that raises it to plant level. Its low noise input is a dual differential stage '
         'that strongly rejects common mode signals. In front of it sits a common mode filter that barely '
         'touches the microphone signal but heavily attenuates radio frequency pickup. A low pass filter '
         'near forty kilohertz suppresses interference from television monitors and lighting systems. Gain '
         'is set by an optically coupled, light dependent resistor, so sensitivity can be adjusted '
         'remotely over a thirty decibel range without spoiling the low noise. The brochure says that '
         'control runs on one shielded pair for a thousand feet or more. The archive puts the M8200 at C F '
         'T O in 1988 and Centennial College in 1994, where a drawing shows it next to talkback and '
         'cough-off outputs. The result was clean gain, adjustable from wherever the operator sat.'),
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
        'narration': ('This is the whole idea in a single button. On an R2K console input module, the channel ON button '
         "sends the signal to the four stereo program buses, the two mono mix buses, and the channel's "
         "direct output. Pressing it does more than pass audio. In the manual's words, it generates timer "
         "reset and mute control. The timer reset bus runs to the console's timer electronics, and any "
         'module can be jumpered to reset it. The mute control can be jumpered to mute bus A, B or C, and '
         'those buses can silence the control room and studio monitor outputs and the cue speaker. Four '
         'programmable control outputs give channel on and channel off tallies, or event pulses for '
         'outside equipment. The earlier Renaissance drawings carry the same signals: a tally for channel '
         'on, a mute bus, and a timer reset bus. One press puts the channel on the program bus, mutes the '
         'speakers, lights the tally and resets the timer.'),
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
                ('Consoles/1990-1999/Renaisance/1994 - Renaisance - 14-295-02-001 - OPTO-ISOLATOR ASSEMBLY SCHEMA '
                 'TIC.jpg'),
                "Renaissance opto-isolator assembly schematic, part of the console's control logic",
            ],
            [
                'ADVERTISEMENTS/brochure - renaissence console/19xx - AD - Renaissance console 001.jpg',
                'Renaissance console brochure',
            ],
        ],
    },
]
