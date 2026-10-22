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
    "logline": "Compression, limiting and de-essing from the M406 to the M466, and the narrow edgewise meter in the M466M and M467 "
               "that showed the operator how much the compressor was taking away.",
    "timeline": [
        (1968, "M406 compressor-limiter: schematic B 406-02-001 and package outline C 406-09-001, July 1968. The archive's manual is CFTO-TV's file copy.",
         D + "M406/1968 - M406 - P1.jpg"),
        (1969, "M406B, December 1969 (schematic B 406-02-010, drawn DJG). Ratios 2:1 to 10:1 plus limit, and a de-ess control giving up to 8 dB of extra high-frequency compression.",
         D + "M406B/1969 - M406B - P5.jpg"),
        (1971, "M415 compressor amplifier: a mic/line amplifier with 5:1 compression and an optional expander, in its own case.",
         D + "M415/1971 - M415 - p4.jpg"),
        (1972, "Ad: a TV production console for CFTO-TV and CHAN-TV 'with comprehensive equalizer, compressor'. M406B(C) module layout, March 1972.",
         "ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg"),
        (1975, "US price schedule, 1 May 1975: M406B $435; 'Edgewise gain reduction meter for M406B' $50.",
         D + "M406B/1975 - M406B - PRICE LIST - PRICE LIST.jpg"),
        (1976, "M466 compressor-limiter: 6-106 control amplifier, July 1976; layout, August. M466M compressor meter, September. "
               "M467 noise gate and meter, December. Job 76045 CFTO.",
         D + "M466/1976 - M466 - IMG_4629.jpg"),
        (1977, "M466/M466C functional diagram (10/77, eng. RKB). M467 schematic issue 7. The L2042 and L3242 list the M466 and M467 as options.",
         D + "M466/1977 - 466-01-001 - M466C LIMITER - COMPRESSOR MODULE FUNCTIONAL DIAGRAM - DRN DB - ENG RKB - ISS 2.jpg"),
        (1979, "M466N insert meter module schematic, February 1979. Maryland L3242A, job 790236, with the M467.",
         D + "M466/1979 - 466-02-004 - M466N INSERT METER MODULE SCHEMATIC - DRN EH FEB-79 - ENG ELJ - ISS 1.png"),
        (1985, "ST2442/ST3642 consoles: twelve patchable processing positions. M467/M567 manual, issue 1, September 1985.",
         D + "M467/1985 - M467 - 567 - P001 - Title Page.jpg"),
        (1988, "CFTO's ST console: 'processing modules may be M562 EQ, M564 HP/LP filter, M566 lim/comp, M566M meter, M567 noisegate'.",
         "Consoles/1980-1989/BIG CFTO TV done/1988 - BIG CFTO TV done - 3642-02-009 - CHASSIS GROUND NQE PROCESSING MODULES MAY.jpg"),
        (1993, "Job 93021: a TTC evaluation package with the M462, M464, M466 and M467.",
         "Consoles/1990-1999/93021 - TTC/1993 - 93021-01-001 - TTC EVALUATION PACKAGE FUNCTIONAL - DRN PA - ENG PA - ISS 1.jpg"),
        (1995, "M8207 compressor-limiter for the M8200 frame: a VCA gain cell, 'virtually transparent'. Manual issue 1, 6 December 1995.",
         D + "M8207/1995 - M8207 - audio compressor - limiter 001.jpg"),
    ],
    "beats": [
        ("Cold open: the needle that falls",
         "Look at the meter, not the knobs. On most consoles a needle jumps up when the sound gets louder. "
         "On this one it rests at zero and falls. Every decibel it drops is a decibel the compressor next to it has taken away. "
         "This episode is about that needle: Ward-Beck's compressors, the M406 and the M466, the de-esser inside them, "
         "and the narrow meter module that showed the operator what they were doing.",
         [(D + "M466/1976 - M466 - IMG_4629.jpg", "M466 compressor-limiter and M467 noise gate and meter, side by side, 1976|9")]),

        ("Why broadcasters squeeze",
         "A live voice covers a huge range, from a whisper to a shout. A transmitter, a tape machine or a phone line handles much less. "
         "Push the peaks too hard and the transmitter overmodulates. Let the quiet parts drop and they disappear under the road noise in a listener's car. "
         "Ward-Beck's first manual explained it in two sentences. A compressor reduces the dynamic range of the program. "
         "A limiter prevents overload distortion from excessive peaks. The M406 could be set up to do either job.",
         [(D + "M406/1968 - M406 - P4.jpg", "M406 manual, 1968|1: 'The object of a compressor is to reduce the dynamic range…'")]),

        ("1968: the M406 at CFTO",
         "The M406 compressor-limiter is one of Ward-Beck's first processing cards. Its schematic and package outline were drawn in July 1968. "
         "The archive's copy of its manual has a rubber stamp on the cover: 'Property of CFTO-TV Eng. Dept. Do not remove.' "
         "CFTO in Toronto was an early, loyal client. "
         "In 1972 Ward-Beck advertised a forty-mixer TV production console for CFTO and CHAN-TV Vancouver, "
         "'with comprehensive equalizer, compressor' and more.",
         [(D + "M406/1968 - M406 - P1.jpg", "M406 manual, 1968|1: 'Property of CFTO-TV Eng. Dept. Do not remove'"),
          (D + "M406/1968 - M406 - B 406-02-001 - M406 COMPRESSOR - SCHEMATIC.jpg", "B 406-02-001, M406 compressor schematic, July 1968|1"),
          ("ADVERTISEMENTS/1972 - AD - wbsps - ad - 001.jpg", "1972|5 ad: CFTO-TV and CHAN-TV console 'with comprehensive equalizer, compressor'")]),

        ("A compressor the size of a fader",
         "Rodger Beck wrote a paper on it, 'A Unique Compressor Limiter'. His conclusion lists what mattered: fully balanced, "
         "five compression ratios, low distortion, and it 'occupies approximately the space allocated for a conventional straight line mixing attenuator'. "
         "A whole compressor in the space of one fader. "
         "The M406B followed in December 1969, with three stacks of concentric knobs for threshold, compression and recovery. "
         "Its gain element, a transistor switched on and off far above the audio band.",
         [(D + "M406/19xx - M406 - DOC - WBS - Rodger Beck - A Unique Compressor Limiter 06.jpeg",
           "Rodger Beck, 'A Unique Compressor Limiter', page 6: the conclusion"),
          (D + "M406M/1968 - M406M - Compressors.jpg", "Four M406B compressors in a frame")]),

        ("Threshold, ratio, attack and release",
         "Four words explain any compressor. Threshold is where it starts working. "
         "Ratio is how hard it pushes back. On the M406B at 3 to 1, a 3 dB rise at the input gives 1 dB more at the output. "
         "It offered 2 to 10 to 1, plus a limit position steeper than 20 to 1. "
         "Attack is how fast it reacts: 10 milliseconds compressing, 100 microseconds limiting. "
         "Release, Ward-Beck's recovery, is how fast it lets go, up to 5 seconds. "
         "The manual recommends 2 to 1 for dialogue and 3 or 5 to 1 for 'more erratic music'. "
         "And it says to work halfway up the slope, so the unit can pull loud passages down and let quiet ones come back up.",
         [(D + "M406B/1969 - M406B - P4.jpg", "M406B technical data, 1969|2: ratios, 25 dB range, attack and recovery"),
          (D + "M406/1968 - M406 - P5.jpg", "M406 operating procedure: set up 'about a point of reference up the slope of compression'")]),

        ("The first de-esser",
         "Close-miked voices have one stubborn problem: the letter S. Sibilance carries a lot of energy above a few kilohertz, "
         "and a compressor set for the whole voice lets it straight through. "
         "The M406B handled this with a small knob on top of the recovery control, marked de-ess, from 0 to 8. "
         "It added up to 8 dB of extra high-frequency compression. "
         "The manual is specific: use it only on the 2 to 1 slope, with a short recovery, to help reduce sibilance in a person's voice.",
         [(D + "M406B/1969 - M406B - P5.jpg", "M406B operation: the DE-ESS control, 0 to 8 dB"),
          (D + "M406/1968 - M406 - W-B406-a.jpg", "M406 comp/lim/de-esser, a technician's redrawn schematic (W-B406), showing the de-ess switch")]),

        ("Gain reduction you can see",
         "A compressor works out of sight, so it needs a meter. The M406 had a selector on its middle knob, VU or GR. "
         "In VU, an external meter showed output level. In GR it read zero when compression began and swung downward, in decibels, as the compressor worked. "
         "Ward-Beck sold the meter separately. The United States price schedule for May 1975 lists the M406B at 435 dollars, "
         "and on the next line, 'Edgewise gain reduction meter for M406B', at 50 dollars. "
         "Edgewise means a meter turned on its side, narrow enough to fit a console strip.",
         [(D + "M406B/1975 - M406B - PRICE LIST - PRICE LIST.jpg",
           "US price schedule, 1 May 1975|8: M406B $435, 'Edgewise gain reduction meter for M406B' $50")]),

        ("1976: the M466",
         "By 1976 the console had changed, and so had the compressor. The M466 compressor-limiter is a plug-in card 1.6 inches wide, made for the 460-series frames."
         "The main idea is separation. The compressor and the limiter are two independent circuits, each with its own threshold, release and insert button. "
         "The compressor has four slopes, 1.5, 2, 3 and 5 to 1, and up to 16 dB of make-up gain. "
         "The limiter is fixed at 50 to 1, with a green light at 6 dB of limiting and a yellow one at 12. "
         "The front-panel drawing calls 12 dB an overload. If it stays lit, turn the fader down.",
         [(D + "M466/1976 - M466 - P45 - Front Panel.jpg", "466-04-002, M466 front panel, redrawn 10/1977|10"),
          (D + "M466/1976 - M466 - Compressors.jpg", "A pair of M466 compressor-limiters")]),

        ("How the M466 turns the gain down",
         "Inside, the M406's chopper is gone. The M466 uses an electronic attenuator that works as a voltage multiplier, "
         "with the audio on one input and a control voltage on the other. Its four transistors are thermally coupled, "
         "so the console's heat doesn't change the gain. "
         "A plug-in card, the 6-106 compressor control amplifier, drawn in July 1976, shapes that control voltage. "
         "Its logarithmic amplifier makes the compression slope a straight line in decibels. "
         "The compressor's detector produces a positive voltage, with a 10 millisecond attack. "
         "The limiter's detector produces a negative one, with a 50 microsecond attack. Both are summed and drive the same attenuator.",
         [(D + "M466/1976 - 6-106-02-001 - 6-106 COMPRESSOR CONTROL AMPLIFIER SCHEMATIC - DRN MRW - ISS 5.jpg",
           "B 6-106-02-001, compressor control amplifier schematic, July 1976|9"),
          (D + "M466/1976 - M466 - P12 - 4-1.jpg", "M466 compressor transfer characteristics: four slopes, make-up gain up to +16")]),

        ("De-essing, the M466 way",
         "On the M466, the de-esser is a frequency-dependent compressor. "
         "Press DS and a filter goes into the compressor's control path, so only frequencies above a chosen point, anywhere from 1 to 6 kilohertz, can push the gain down. "
         "The same switch halves the release time. The audio isn't filtered. The whole signal dips for an instant when an S comes through. "
         "The manual says to run it like a peak limiter, so gain reduction happens only on high-frequency peaks. "
         "Ward-Beck's ST console brochure suggests using these cards as 'anti-sibilance controllers in individual microphone channels'.",
         [(D + "M466/1976 - M466 - P08 - 2-2.jpg", "M466 circuit description: 'DE-ESS Control'"),
          (D + "M466/1976 - M466 - P10 - 3-1.jpg", "M466 operating instructions: sibilance 'predominant in the 1 kHz to 6 kHz range'")]),

        ("The vertical meter",
         "The M466 has no meter of its own. Its technical data says only 'provision for external VU meter'. "
         "The meter lives next door, in the M466M compressor meter of September 1976 or in the M467: "
         "a lit edgewise VU meter standing upright, because a standard VU meter is wider than the whole module. "
         "The scale runs top to bottom: plus 3, zero VU, minus 5, minus 10, infinity. "
         "With no signal, the meter is biased to read zero. As the compressor works, the needle falls. "
         "Limiting doesn't move it. That shows on the two lights. "
         "Three buttons marked COMP TIE link compressors on one of two buses. "
         "The unit with the highest control voltage controls them all, so a stereo pair turns down together and the image doesn't shift.",
         [(D + "M466/1976 - M466 - IMG_4628.jpg", "The M467's edgewise meter resting at 0 VU beside an M466"),
          (D + "M466M/1976 - M466M - wbsps - module - m466m meter 001.jpg", "M466M compressor meter module, 1976|9"),
          (D + "M466/1976 - M466 - P08 - 2-2.jpg", "'…a 0 VU reading on an external VU meter (approx. 0.6 V)'")]),

        ("The gate beside the meter",
         "Below the M467's meter is the opposite of a compressor: a noise gate. "
         "When the signal falls below the threshold, anywhere from 0 to minus 50 dBm, the gate turns the channel down by up to 50 dB, "
         "releasing over a tenth of a second to 5 seconds. Its attack is set at the factory to about 1 millisecond. "
         "Any faster, the manual warns, and you get 'an audible Fourier click'. "
         "Inside is a differential amplifier. A field-effect transistor shorts one input for unity gain, and when it switches off, the two paths cancel. "
         "The ST brochure suggests it for interviews, against studio or street noise.",
         [(D + "M467/1976 - 467-01-001 - NOISE GATE & METER MODULE FUNCTIONAL DIAGRAM - DRN DNM - ISS 3.jpg",
           "B 467-01-001, noise gate and meter module functional diagram, Dec 1976|9"),
          (D + "M467/1976 - M467 - wbsps - module - m467 noise gate and meter module 002.jpg",
           "M467: meter, comp tie, attenuation, threshold, release")]),

        ("Who used them",
         "The archive ties the M466 and M467 to the big TV consoles of the late seventies: "
         "CFTO's job 76045, then the L2042 and L3242, whose specifications list the M466 limiter-compressor and M467 noise gate as options. "
         "Next came the L3242A and L2042A in 1978, and in 1979 Maryland's L3242A, which used the M467. "
         "In the eighties the ST consoles had twelve patchable processing positions for cards like these. "
         "In 1993 an evaluation package for the TTC still listed the M466 and M467. "
         "[ARCHIVIST: confirm that TTC is the Toronto Transit Commission, and what the package was for.]",
         [(D + "M466/19xx - M466 - DOC - L3242 - P05.jpg", "L3242 audio console specification: optional M466 and M467"),
          ("Consoles/1980-1989/WBS St Series Stereo Console/1985 - ST - 027.jpg", "ST series brochure, 1985|18: 'M466 Monaural Limiter/Compressor/De-esser'"),
          ("Consoles/1990-1999/93021 - TTC/1993 - 93021-01-001 - TTC EVALUATION PACKAGE FUNCTIONAL - DRN PA - ENG PA - ISS 1.jpg",
           "Job 93021, TTC evaluation package, 1993|26")]),

        ("The 500-series twins: M566 and M567",
         "The 500-series consoles got their own dynamics cards. A September 1985 manual covers the M467 and M567 together. "
         "The M467 works with the M460, M470 and M490 module families, and the M567 with the M520, M550 and M560. "
         "The circuits are the same. The difference is 'the escutcheon colour and the knob types': black for the M467, charcoal for the M567. "
         "CFTO's 1988 ST drawings list an M566 limiter-compressor, an M566M meter and an M567 noise gate. "
         "[ARCHIVIST: no M566 manual, photo or schematic has been found. Was it an M466 in charcoal, like the M567?]",
         [(D + "M467/1985 - M467 - 567 - P001 - Title Page.jpg", "M467/M567 noise gate and meter module manual, issue 1, Sept 1985|18"),
          ("Consoles/1980-1989/BIG CFTO TV done/1988 - BIG CFTO TV done - 3642-02-009 - CHASSIS GROUND NQE PROCESSING MODULES MAY.jpg",
           "'Processing modules may be M562 EQ, M564 HP/LP filter, M566 lim/comp., M566M meter, M567 noisegate', 1988|21")]),

        ("Close: the sound of control",
         "What did all this do to broadcast sound? It made it steady. A newsreader stays at one level from the first word to the last. "
         "A shout doesn't overmodulate the transmitter, and a murmur isn't lost in road noise. "
         "Rodger Beck's stated goal was 'indiscernible automatic control of program transmission'. "
         "Twenty years later, the 1995 M8207 did the job on a card for the M8200 frame, with a VCA and a modest 2 to 1 ratio. "
         "Ward-Beck called it 'virtually transparent', and pitched it at digital workstations. "
         "The goal hadn't changed. Only the needle was gone.",
         [(D + "M406/19xx - M406 - DOC - WBS - Rodger Beck - A Unique Compressor Limiter 05.jpeg",
           "Rodger Beck, 'A Unique Compressor Limiter', page 5: the chopper technique"),
          (D + "M8207/1995 - M8207 - audio compressor - limiter 001.jpg", "M8207 audio compressor/limiter data sheet, 1995|28")]),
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
        "narration": "The M466 compressor-limiter takes its input through a bridging stage, so the INSERT switch can bypass the whole unit "
                     "while the circuit still sees the program, letting the operator set it up before switching it in. "
                     "Two input amplifiers feed an electronic attenuator that works as a voltage multiplier, built from three integrated circuits "
                     "and four thermally coupled transistors for stability over temperature. Its output feeds two separate threshold switches. "
                     "The compressor side runs through the de-ess filter to an amplifier and full-wave rectifier, producing a positive control voltage "
                     "with a ten millisecond attack. The limiter side has its own amplifiers and rectifier, producing a negative voltage with a fifty microsecond attack. "
                     "Both go to the 6-106 control amplifier, which sets each release, takes a logarithm for straight slopes in decibels, sums them, "
                     "and drives the attenuator and two limit lights at six and twelve decibels.",
        "sources": [D + "M466/1976 - M466 - P07 - 2-1.jpg.md", D + "M466/1976 - M466 - P08 - 2-2.jpg.md",
                    D + "M466/1976 - M466 - P09 - 2-3.jpg.md", D + "M466/1976 - M466 - P32 - 6-106-1-1.jpg.md",
                    D + "M466/1976 - M466 - P33 - 6-106-1-2.jpg.md"],
        "pictures": [
            [D + "M466/1977 - 466-01-001 - M466C LIMITER - COMPRESSOR MODULE FUNCTIONAL DIAGRAM - DRN DB - ENG RKB - ISS 2.jpg",
             "B 466-01-001, M466/M466C limiter-compressor functional diagram, 10/1977|10"],
            [D + "M466/1976 - M466 - P07 - 2-1.jpg", "M466 circuit description, page 2-1"],
            [D + "M466/1976 - M466 - P08 - 2-2.jpg", "M466 circuit description, page 2-2"],
            [D + "M466/1976 - 6-106-02-001 - 6-106 COMPRESSOR CONTROL AMPLIFIER SCHEMATIC - DRN MRW - ISS 5.jpg",
             "6-106 compressor control amplifier schematic, 1976|9"],
        ],
    },
    {
        "code": "M467",
        "title": "Inside the M467",
        "cut": True,
        "narration": "The M467 noise gate and meter module runs at unity gain. Two integrated circuits form the input amplifier, "
                     "and the signal splits to both inputs of a differential amplifier. While a field-effect transistor conducts, it shorts the non-inverting input "
                     "and the stage simply inverts, so the audio passes untouched. When the transistor turns off, the two paths subtract, "
                     "and the attenuation control sets how far they cancel, up to fifty decibels. "
                     "A separate control channel amplifies and rectifies the program, or an external key, into a comparator set by the threshold control, "
                     "from zero to minus fifty dBm. A capacitor sets the release, from a tenth of a second to five seconds, and an attack network is trimmed "
                     "at the factory to about one millisecond, since anything faster gives an audible click. "
                     "The module also carries an edgewise VU meter wired as the gain reduction meter for a companion M466, and the compressor tie switches.",
        "sources": [D + "M467/1985 - M467 - M567 - Noise Gate and Meter Module.pdf"],
        "pictures": [
            [D + "M467/1977 - 467-02-001 - NOISEGATE & METER MODULE SCHEMATIC - DRN AF - ISS 7.jpg",
             "B 467-02-001, noise gate and meter module schematic, Oct 1977|10"],
            [D + "M467/1976 - 467-01-001 - NOISE GATE & METER MODULE FUNCTIONAL DIAGRAM - DRN DNM - ISS 3.jpg",
             "Noise gate and meter module functional diagram, 1976|9"],
            [D + "M467/1976 - M467 - wbsps - module - m467 noise gate and meter module 002.jpg", "The M467"],
        ],
    },
    {
        "code": "M8207",
        "title": "Inside the M8207",
        "cut": True,
        "narration": "The M8207 of 1995 shows how far the gain element had moved in twenty-five years. "
                     "Its input is an instrumentation stage with seventy-five decibels of common mode rejection, trimmed at the factory, "
                     "and a screwdriver sensitivity control at the front of the card. "
                     "The gain cell is an integrated, current-in, current-out voltage controlled amplifier, with an op-amp turning its current back into voltage. "
                     "Control is feed-forward: a full-wave rectifier takes the signal before the gain cell, smooths it with a ten microsecond attack "
                     "and a ten millisecond decay for the limiter, and passes it through a logarithmic stage. "
                     "The compressor works at a gentle one point seven five to one and the limiter at five to one, with a two second compressor release. "
                     "An actively balanced output gives three decibels of make-up gain and two outputs, one under an ohm for splitter networks.",
        "sources": [D + "M8207/1995 - M8207 - 8207-02-001 - COMPONENT LAYOUT.wp.md"],
        "pictures": [
            [D + "M8207/1995 - M8207 - audio compressor - limiter 001.jpg", "M8207 audio compressor/limiter, 1995|28"],
            [D + "M8207/1995 - M8207 - audio compressor - limiter 002.jpg", "M8207 data sheet, page 2"],
        ],
    },
]
