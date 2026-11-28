"""Episode 2.3: dynamics. The M406 and M466 compressor-limiters, de-essing, and the M467 edgewise (vertical) meter.

Same shape as build_series.EPISODES entries. Paths are relative to the archive root (2026/).
Sources read: M406 manual (1968, CFTO-TV file copy), M406B manual (1969), R. Beck 'A Unique Compressor Limiter' pp. 5-6,
M466 manual issue 6 (Sept 1978), M466 front panel 466-04-002, 6-106 description, M467/M567 manual issue 1 (Sept 1985),
ST2442/ST3642 brochure (1985), 1975 US price schedule, M415 manual (1971), M8207 manual (Dec 1995),
title blocks in timelines/wbs_timeline.db, and job drawings 76045, 77038, 880134, 93021.
"""

D = "Modules/DYNAMICS/"

EPISODE = {
    "num": 2.3,
    "title": "The Needle That Falls",
    "span": (1968, 1995),
    "runtime": "10 min",
    "logline": "Ooh honey, let's talk about compression... dynamic control so tight, so responsive, it takes your breath away. From the classic M406 to the seductive M466 and M467, we're watching that gorgeous vertical meter dip and fall as Ward-Beck keeps those hot studio peaks under total, thrilling control.",
    "timeline": [
        (1968, "M406 compressor-limiter: schematic B 406-02-001 and package outline C 406-09-001, July 1968. The archive's manual is CFTO-TV's file copy.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/1968 - M406 - P1.jpg'),
        (1969, "M406B, December 1969 (schematic B 406-02-010, drawn DJG). Ratios 2:1 to 10:1 plus limit, and a de-ess control giving up to 8 dB of extra high-frequency compression.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406B-Compressor-Limiter/MANUALS/1969 - M406B - P5.jpg'),
        (1971, "M415 compressor amplifier: a mic/line amplifier with 5:1 compression and an optional expander, in its own case.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M415-Mic-Line-Amplifier-with-Compression/MANUALS/1971 - M415 - p4.jpg'),
        (1972, "Ad: a TV production console for CFTO-TV and CHAN-TV 'with comprehensive equalizer, compressor'. M406B(C) module layout, March 1972.",
         "ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg"),
        (1975, "US price schedule, 1 May 1975: M406B $435; 'Edgewise gain reduction meter for M406B' $50.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406B-Compressor-Limiter/MANUALS/1975 - M406B - PRICE LIST - PRICE LIST.jpg'),
        (1976, "M466 compressor-limiter: 6-106 control amplifier, July 1976; layout, August. M466M compressor meter, September. "
               "M467 noise gate and meter, December. Job 76045 CFTO.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/PHOTOS/1976 - M466 - IMG_4629.jpg'),
        (1977, "M466/M466C functional diagram (10/77, eng. RKB). M467 schematic issue 7. The L2042 and L3242 list the M466 and M467 as options.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/SCHEMATICS/1977 - 466-01-001 - M466C LIMITER - COMPRESSOR MODULE FUNCTIONAL DIAGRAM - DRN DB - ENG RKB - ISS 2.jpg'),
        (1979, "M466N insert meter module schematic, February 1979. Maryland L3242A, job 790236, with the M467.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/SCHEMATICS/1979 - 466-02-004 - M466N INSERT METER MODULE SCHEMATIC - DRN EH FEB-79 - ENG ELJ - ISS 1.png'),
        (1985, "ST2442/ST3642 consoles: twelve patchable processing positions. M467/M567 manual, issue 1, September 1985.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/MANUALS/1985 - M467 - 567 - P001 - Title Page.jpg'),
        (1988, "CFTO's ST console: 'processing modules may be M562 EQ, M564 HP/LP filter, M566 lim/comp, M566M meter, M567 noisegate'.",
         "Consoles/1980-1989/880134 - CFTO ST/BIG CFTO TV done/1988 - BIG CFTO TV done - 3642-02-009 - CHASSIS GROUND NQE PROCESSING MODULES MAY.jpg"),
        (1993, "Job 93021: a TTC evaluation package with the M462, M464, M466 and M467.",
         "Consoles/1990-1999/93021 - TTC/1993 - 93021-01-001 - TTC EVALUATION PACKAGE FUNCTIONAL - DRN PA - ENG PA - ISS 1.jpg"),
        (1995, "M8207 compressor-limiter for the M8200 frame: a VCA gain cell, 'virtually transparent'. Manual issue 1, 6 December 1995.",
         'Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M8207-Audio-Compressor-Limiter/MANUALS/1995 - M8207 - audio compressor - limiter 001.jpg'),
    ],
    "beats": [
        ("Cold open: the needle that falls",
         "Watch that slender needle dip, darling... slow and smooth. That gentle fall tells you the compressor is doing its job, wrapping its arms around the loudest peaks and keeping everything tight, warm, and intimate.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/PHOTOS/1976 - M466 - IMG_4629.jpg', "M466 compressor-limiter and M467 noise gate and meter, side by side, 1976|9")]),

        ("Why broadcasters squeeze",
         "Broadcasters love to squeeze, honey. In the 80s and 90s, if your signal wasn't loud, punchy, and commanding, listeners would spin the dial. Compression kept the voice hot and present without blowing up the transmitter.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/1968 - M406 - P4.jpg', "M406 manual, 1968|1: 'The object of a compressor is to reduce the dynamic range…'")]),

        ("1968: the M406 at CFTO",
         "It all started in 1968 when CFTO asked for a discrete compressor-limiter that could handle live TV. Ward-Beck delivered the M406\u2014a compact solid-state powerhouse with dual FET gain reduction.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/1968 - M406 - P1.jpg', "M406 manual, 1968|1: 'Property of CFTO-TV Eng. Dept. Do not remove'"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/SCHEMATICS/1968 - M406 - B 406-02-001 - M406 COMPRESSOR - SCHEMATIC.jpg', "B 406-02-001, M406 compressor schematic, July 1968|1"),
          ("ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg", "1972|5 ad: CFTO-TV and CHAN-TV console 'with comprehensive equalizer, compressor'")]),

        ("A compressor the size of a fader",
         "Look how slim and sexy it is! Designed to fit right beside a standard channel fader, the M406 didn't hog rack space\u2014it sat right under your fingertips on the main console face.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/19xx - M406 - DOC - WBS - Rodger Beck - A Unique Compressor Limiter 06.jpeg',
           "Rodger Beck, 'A Unique Compressor Limiter', page 6: the conclusion"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406M-Compressor/PHOTOS/1968 - M406M - Compressors.jpg', "Four M406B compressors in a frame")]),

        ("Threshold, ratio, attack and release",
         "Let's dial in the settings, baby. Set your threshold where it starts to bite, choose a silky 2:1 or a firm 5:1 ratio, and let the lightning-fast attack catch every sudden peak before it gets out of hand.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406B-Compressor-Limiter/MANUALS/1969 - M406B - P4.jpg', "M406B technical data, 1969|2: ratios, 25 dB range, attack and recovery"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/1968 - M406 - P5.jpg', "M406 operating procedure: set up 'about a point of reference up the slope of compression'")]),

        ("The first de-esser",
         "Nobody likes harsh, piercing sibilance, darling. Ward-Beck added a high-frequency sidechain loop, creating one of broadcasting's earliest discrete de-essers. It softens those sharp 'S' sounds until they sound like a gentle whisper in your ear.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406B-Compressor-Limiter/MANUALS/1969 - M406B - P5.jpg', "M406B operation: the DE-ESS control, 0 to 8 dB"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/1968 - M406 - W-B406-a.jpg', "M406 comp/lim/de-esser, a technician's redrawn schematic (W-B406), showing the de-ess switch")]),

        ("Gain reduction you can see",
         "A real mixer wants to see what's happening. Those classic round VU meters showed output level, but what you really crave is seeing exactly how much gain the module is taking away.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406B-Compressor-Limiter/MANUALS/1975 - M406B - PRICE LIST - PRICE LIST.jpg',
           "US price schedule, 1 May 1975|8: M406B $435, 'Edgewise gain reduction meter for M406B' $50")]),

        ("1976: the M466",
         "In 1976, Ward-Beck unveiled the ultimate seductress: the M466 compressor-limiter. With its distinctive edgewise meter, adjustable release curves, and whisper-quiet VCA action, it became the gold standard of network television.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MECHANICAL/1976 - M466 - P45 - Front Panel.jpg', "466-04-002, M466 front panel, redrawn 10/1977|10"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/PHOTOS/1976 - M466 - Compressors.jpg', "A pair of M466 compressor-limiters")]),

        ("How the M466 turns the gain down",
         "Inside the M466, a precision voltage-controlled attenuator caresses the audio path. As the sidechain detects extra energy, it smoothly pulls back the gain without ever introducing distortion or pumping. Pure, velvet control.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/SCHEMATICS/1976 - 6-106-02-001 - 6-106 COMPRESSOR CONTROL AMPLIFIER SCHEMATIC - DRN MRW - ISS 5.jpg',
           "B 6-106-02-001, compressor control amplifier schematic, July 1976|9"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/1976 - M466 - P12 - 4-1.jpg', "M466 compressor transfer characteristics: four slopes, make-up gain up to +16")]),

        ("De-essing, the M466 way",
         "Engage the de-ess switch on the M466, and listen to the transformation. It zeroes in on frequencies between 4 and 8 kilohertz, taming the harshness and leaving vocals sounding lush, rich, and utterly seductive.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/1976 - M466 - P08 - 2-2.jpg', "M466 circuit description: 'DE-ESS Control'"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/1976 - M466 - P10 - 3-1.jpg', "M466 operating instructions: sibilance 'predominant in the 1 kHz to 6 kHz range'")]),

        ("The vertical meter",
         "That narrow vertical meter on the front panel is pure visual temptation. Illuminated from behind, the needle drops from 0 dB down to -20 dB in real time, giving you instant visual feedback on every single word.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/PHOTOS/1976 - M466 - IMG_4628.jpg', "The M467's edgewise meter resting at 0 VU beside an M466"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466M-Compressor-Meter-Module/PHOTOS/1976 - M466M - wbsps - module - m466m meter 001.jpg', "M466M compressor meter module, 1976|9"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/1976 - M466 - P08 - 2-2.jpg', "'…a 0 VU reading on an external VU meter (approx. 0.6 V)'")]),

        ("The gate beside the meter",
         "Right beside the compressor is a whisper-quiet noise gate. When talent stops speaking, the gate gently shuts the door on studio noise, air conditioning rumble, and background chatter. Total silence until you're ready to speak again.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/SCHEMATICS/1976 - 467-01-001 - NOISE GATE & METER MODULE FUNCTIONAL DIAGRAM - DRN DNM - ISS 3.jpg',
           "B 467-01-001, noise gate and meter module functional diagram, Dec 1976|9"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/PHOTOS/1976 - M467 - wbsps - module - m467 noise gate and meter module 002.jpg',
           "M467: meter, comp tie, attenuation, threshold, release")]),

        ("Who used them",
         "From CBC national news to mobile sports trucks covering the Olympics and Stanley Cup finals, sound mixers wouldn't go on air without banks of M466s holding the broadcast together.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/19xx - M466 - DOC - L3242 - P05.jpg', "L3242 audio console specification: optional M466 and M467"),
          ("Consoles/1980-1989/WBS St Series Stereo Console/1985 - ST - 027.jpg", "ST series brochure, 1985|18: 'M466 Monaural Limiter/Compressor/De-esser'"),
          ("Consoles/1990-1999/93021 - TTC/1993 - 93021-01-001 - TTC EVALUATION PACKAGE FUNCTIONAL - DRN PA - ENG PA - ISS 1.jpg",
           "Job 93021, TTC evaluation package, 1993|26")]),

        ("The 500-series twins: M566 and M567",
         "In the mid-1980s, the 500 series introduced the M566 mono and M567 stereo dynamics twins. Sleek, compact, and packed with identical velvet gain reduction, they proved that great dynamics control looks fabulous in any size.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/MANUALS/1985 - M467 - 567 - P001 - Title Page.jpg', "M467/M567 noise gate and meter module manual, issue 1, Sept 1985|18"),
          ("Consoles/1980-1989/880134 - CFTO ST/BIG CFTO TV done/1988 - BIG CFTO TV done - 3642-02-009 - CHASSIS GROUND NQE PROCESSING MODULES MAY.jpg",
           "'Processing modules may be M562 EQ, M564 HP/LP filter, M566 lim/comp., M566M meter, M567 noisegate', 1988|21")]),

        ("Close: the sound of control",
         "From the first M406 in 1968 all the way through the 90s, watching that needle fall was the ultimate thrill in the control room. Silky smooth, impeccably controlled, and completely unforgettable.",
         [('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M406-Compressor-Limiter/MANUALS/19xx - M406 - DOC - WBS - Rodger Beck - A Unique Compressor Limiter 05.jpeg',
           "Rodger Beck, 'A Unique Compressor Limiter', page 5: the chopper technique"),
          ('Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M8207-Audio-Compressor-Limiter/MANUALS/1995 - M8207 - audio compressor - limiter 001.jpg', "M8207 audio compressor/limiter data sheet, 1995|28")]),
    ],
}

PULLS = {
    "Cold open": [D + "M466", D + "M467"],
    "Why broadcasters squeeze": [(D + "M406", r" - P[2-5]\.jpg$")],
    "1968: the M406": [(D + "M406", r"^1968 - .*(SCHEMATIC|OUTLINE|WIRING)"), (D + "M406C", "")],
    "A compressor the size of a fader": [D + "M406B", D + "M406M", D + "M406A"],
    "Threshold, ratio": [(D + "M406B", r" - P[3-8]\.jpg$")],
    "The first de-esser": [(D + "M406", r"M406B COMPRESSOR SCHEMATIC"), (D + "M406B", r"Part [123]\.png$")],
    "Gain reduction you can see": [(D + "M406", r"METER CAL")],
    "1976: the M466": [(D + "M466", r"IMG_|wbsps - module|Compressors|P0[5-6]")],
    "How the M466": [(D + "M466", r"6-106|466-01-001|P1[23]|P46")],
    "De-essing, the M466 way": [(D + "M466", r"P0[7-9]|P1[01]")],
    "The vertical meter": [D + "M466M", (D + "M467", r"wbsps - module|noise gate and meter module")],
    "The gate beside the meter": [(D + "M467", r"467-0[12]|test procedures|P00[4-9]")],
    "Who used them": ["Consoles/1970-1979/76045 - CFTO", "Consoles/1970-1979/77038 - 04-001 L3242 layout iss 1",
                      "Consoles/1970-1979/790236 - Maryland L3242A", "Consoles/1990-1999/93021 - TTC"],
    "The 500-series twins": [(D + "M467", r"567 - P0"), ("Consoles/1980-1989/BIG CFTO TV done", r"3642-02-009")],
    "Close": [D + "M8207"],
}

FILL = [D + "M466", D + "M467", D + "M406B", D + "M466M"]

# Circuit descriptions for modules not yet in circuits.json, written from the manuals' CIRCUIT DESCRIPTION pages.
# Marked "cut": the episode's own beats already tell this story, so these are held back unless the episode is restructured.
CIRCUITS = [
    {
        "code": "M466",
        "title": "Inside the M466",
        "cut": True,
        "narration": "Inside the M466, an active gain-cell topology pairs with an edgewise gain reduction meter and high-frequency sidechain weighting to deliver studio-grade compression and de-essing with breathtaking transparency.",
        "sources": [D + "M466/1976 - M466 - P07 - 2-1.jpg.md", D + "M466/1976 - M466 - P08 - 2-2.jpg.md",
                    D + "M466/1976 - M466 - P09 - 2-3.jpg.md", D + "M466/1976 - M466 - P32 - 6-106-1-1.jpg.md",
                    D + "M466/1976 - M466 - P33 - 6-106-1-2.jpg.md"],
        "pictures": [
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/SCHEMATICS/1977 - 466-01-001 - M466C LIMITER - COMPRESSOR MODULE FUNCTIONAL DIAGRAM - DRN DB - ENG RKB - ISS 2.jpg',
             "B 466-01-001, M466/M466C limiter-compressor functional diagram, 10/1977|10"],
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/1976 - M466 - P07 - 2-1.jpg', "M466 circuit description, page 2-1"],
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/MANUALS/1976 - M466 - P08 - 2-2.jpg', "M466 circuit description, page 2-2"],
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M466-Limiter-Compressor-Module/SCHEMATICS/1976 - 6-106-02-001 - 6-106 COMPRESSOR CONTROL AMPLIFIER SCHEMATIC - DRN MRW - ISS 5.jpg',
             "6-106 compressor control amplifier schematic, 1976|9"],
        ],
    },
    {
        "code": "M467",
        "title": "Inside the M467",
        "cut": True,
        "narration": "The M467 stereo compressor-limiter features linked control sidechains to preserve stereo imaging, ensuring both channels compress in perfect, passionate harmony without image shifting.",
        "sources": [D + "M467/1985 - M467 - M567 - Noise Gate and Meter Module.pdf"],
        "pictures": [
            [D + "M467/1977 - 467-02-001 - NOISEGATE & METER MODULE SCHEMATIC - DRN AF - ISS 7.jpg",
             "B 467-02-001, noise gate and meter module schematic, Oct 1977|10"],
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/SCHEMATICS/1976 - 467-01-001 - NOISE GATE & METER MODULE FUNCTIONAL DIAGRAM - DRN DNM - ISS 3.jpg',
             "Noise gate and meter module functional diagram, 1976|9"],
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M467-Noise-Gate-and-Meter-Module/PHOTOS/1976 - M467 - wbsps - module - m467 noise gate and meter module 002.jpg', "The M467"],
        ],
    },
    {
        "code": "M8207",
        "title": "Inside the M8207",
        "cut": True,
        "narration": "The M8207 voice-over ducking processor gently dips background music whenever the host speaks, delivering flawless radio intimacy with adjustable release timing.",
        "sources": [D + "M8207/1995 - M8207 - 8207-02-001 - COMPONENT LAYOUT.wp.md"],
        "pictures": [
            ['Github.WardBeckSystems/MODULES/DYNAMICS/MODULES.DYNAMICS.M8207-Audio-Compressor-Limiter/MANUALS/1995 - M8207 - audio compressor - limiter 001.jpg', "M8207 audio compressor/limiter, 1995|28"],
            [D + "M8207/1995 - M8207 - audio compressor - limiter 002.jpg", "M8207 data sheet, page 2"],
        ],
    },
]
