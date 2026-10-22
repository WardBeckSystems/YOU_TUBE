# Episode 2.1 draft: the filters, and the parametric equalizers of the 1970s.
# Same shapes as build_series.EPISODES / PULLS / FILL and circuits.json. All paths are relative to 2026/.
# Sources: Modules/FILTERS/* manuals and drawings (OCR in the .md files beside them),
# timelines/wbs_timeline.db (title_blocks, job_modules, prices), ADVERTISEMENTS/NAB photos.

EPISODE = {
    "num": 2.1,
    "title": "Turn the Knob: Filters and Equalizers",
    "span": (1968, 1979),
    "runtime": "10 min",
    "logline": "From the stepped M402 effects equalizer and the M404 hi-lo filter of 1968, through the A and B rework, "
               "to the 1974 M462 state variable equalizer, the M464 filter and the M472 channel equalizer: "
               "how Ward-Beck's equalizers became parametric.",
    "timeline": [
        (1968, "July: M402A effects equalizer schematic 402-02-010, checked by R. Beck. August: M402 and M404 plug connections, "
               "drawn by C. S. O'Connell. September: hi-lo equalizer schematic 404-02-010.",
         "Modules/FILTERS/M402A/1968 - M402A - B 402-02-010 - M402A EFFECTS - EQUALIZER SCHEMATIC.jpg"),
        (1969, "Pathé-Humphries of Canada M1006 console: 18 M402 effects equalizers, 4 M404 hi-lo equalizers, 2 M406A film compressors. "
               "'Something to crow about!' (Broadcasting and Communications, March/April 1969).",
         "ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_122029_020.jpg"),
        (1970, "January: M402A and M404A plug connections and system wiring, drawn by DJG. 22-pin connector. "
               "February: M404A outline drawing, cases designed for side-by-side mounting.",
         "Modules/FILTERS/M402/1970 - 402-02-011 - M402A AND M404A EQUALIZER PLUG CONNECTIONS - DRN DJG - ISS 3.jpg"),
        (1971, "M402B equalizer schematic and PCB redrawn by PHL: presence boost and cut, high-pass filter.",
         "Modules/FILTERS/M402/1971 - 402-02-013 - M402B EQUALIZER MODULE SCHEMATIC - DRN PHIL - ISS 7.jpg"),
        (1974, "July: 4-126 equalizer filter board, drawn by DM. M462 state variable equalizer: continuous frequency, Q and boost-cut. "
               "September: M462B four-band layout.",
         "Modules/FILTERS/M462/1974 - M462 - 001.jpg"),
        (1975, "May US price list: M402B effects equalizer and M404A hi-lo pass filter, $415 each.",
         "ADVERTISEMENTS/NAB photos/1975 - PRICE LIST - PRICE LIST.jpg"),
        (1976, "M464 high-pass low-pass filter schematic, November. CFTO job 76045 uses M462, M462A and M464.",
         "Modules/FILTERS/M464/1976 - M464 - wbsps - module - m464 hp lp filters 002.jpg"),
        (1977, "M472 equalizer for the M470 input (schematic June, layout July; DRN MRW, ENG RKB). L2042 (77012) and L3242 (77038).",
         "Modules/FILTERS/M472/1977 - 472-01-001 - EQUALIZER MODULE FUNCTIONAL DIAGRAM - DRN MRW - ENG RKB - ISS 3.jpg"),
        (1979, "Maryland Center for Public Broadcasting L3242A, project 790236: M462, M462B, M464, M472.",
         "Consoles/1970-1979/790236 - Maryland L3242A/1979 - 790236 - L3242A (2).jpg"),
        (1984, "ST2442/ST3642 brochure: the M462 series 'up to comprehensive four band parametric unit'; M522 channel equalizers.",
         "Modules/FILTERS/M464/19xx - M464 - DOC - 023.jpg"),
        (1985, "M462C/M562C stereo equalizer, manual issue 1, October.",
         "Modules/FILTERS/M462C/1987 - M462C - M462C562C - P001 - Title Page.jpg"),
        (1986, "M472A stereo equalizer, manual issue 1, March.",
         "Modules/FILTERS/M472A/1986 - M472A - P001 - Title Page.jpg"),
        (1994, "M922 stereo equalizer module.",
         "Modules/FILTERS/M922/1994 - M922 - 3c47_3.jpg"),
    ],
    "beats": [
        ("Cold open: something to crow about",
         "Spring 1969. A Ward-Beck ad in Broadcasting and Communications shows a rooster and a console. "
         "The headline says 'Something to crow about!' The customer was Pathé-Humphries of Canada, and the console was the M1006. "
         "The ad lists what was inside: eighteen M402 effects equalizers, four M404 hi-lo equalizers, two M406A film compressors. "
         "Eighteen equalizers in one desk, from a company that was not yet two years old. "
         "This episode is about those equalizers and filters, and about 1974, "
         "when Ward-Beck's equalizer knobs stopped clicking and started to turn.",
         [("ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_122029_020.jpg",
           "'Something to crow about!' M1006 for Pathé-Humphries, 1969|2")]),
        ("1968: the effects equalizer",
         "Episode one met the M402A in passing. Here is where it came from. "
         "The M402A schematic, drawing 402-02-010, is dated July 1968 and checked by R. Beck. "
         "The archive also holds a manual for a plain M402, with plug connections drawn by C. S. O'Connell in August 1968. "
         "That copy is stamped 'Property of CFTO-TV Eng. Dept. Do not remove.' "
         "[ARCHIVIST: which came first, the M402 or the M402A, and how they differ beyond the connector.] "
         "The manual calls it 'a compact, active-lossless equalizer module.' "
         "It mounted on the console's control panel, in line with the channel's straight-line fader, "
         "behind a black anodized, photo-etched escutcheon.",
         [("Modules/FILTERS/M402/1968 - M402 - P1.jpg", "M402 manual, CFTO-TV file copy, 1968|1"),
          ("Modules/FILTERS/M402A/1968 - M402A - wbsps - promo - m402a eq - 001.jpg", "M402A effects equalizer data sheet")]),
        ("Set it up, then punch it in",
         "Every control was a switch. Three stacks of concentric knobs gave high and low boost or cut, "
         "a presence boost at five frequencies from 700 hertz to 5 kilohertz, a mid-low platform, and a 60 hertz notch. "
         "Ward-Beck called the switches transient-free, and the manual explains how they were meant to be used. "
         "With the equalizer switched OUT, the operator sets up the curve while the program stays flat. "
         "Then, 'at the prescribed time,' the selector goes to IN and the pre-set response modifies the program. "
         "That is what an effects equalizer was: a sound you prepare, then cut to.",
         [("Modules/FILTERS/M402/1968 - M402 - P7.jpg", "M402 manual: functions of controls"),
          ("Modules/FILTERS/M402/1968 - 402-09-001 - & 404 EQUALIZER PLUG CONNECTIONS - DRN C.S. O'CONNELL - ISS 2.jpg",
           "M402 and M404 plug connections, drawn by C. S. O'Connell, 1968|1")]),
        ("The M404 hi-lo pass equalizer",
         "Its partner was the M404, the active hi-lo pass equalizer, also 1968. Same case, same panel cutout, same plug. "
         "One knob picks a low cut from 70 hertz to 5 kilohertz. Another picks a high cut from 500 hertz to 12 kilohertz. "
         "Both roll off at 18 decibels per octave. "
         "A third knob chooses HI, LO, or both, and with both in, the manual says, you get a pass-band 'such as telephone effect.' "
         "While one filter is on air, the other can be set up for the next cue.",
         [("Modules/FILTERS/M404/1968 - M404 - P2.jpg", "M404 hi-lo pass equalizer, general description"),
          ("Modules/FILTERS/M404A/1968 - M404A - wbsps - promo - m404a hplp filter - full.jpg", "M404A hi-lo pass filter"),
          ("Modules/FILTERS/M404/1968 - M404 - IMG_0230.jpg", "Inside an M404")]),
        ("Equalizers by the desk",
         "The ads sold these cards by the desk. "
         "The M1024 TV audio production console ad says 'solid-state equalizers, filters, compressors, 20W monitor amplifiers are standard,' "
         "and calls the M1024 'first choice for the progressive TV studio of the 70's.' "
         "The 1968 system wiring drawing shows how the equalizers went in: "
         "each one on a separate power supply from the program amplifiers, shields grounded at one end only, "
         "and the system ground bar run to the station's water pipe.",
         [("ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_122029_019.jpg", "'The New Choice': M1024 TV audio production console"),
          ("Modules/FILTERS/M404/1968 - 404-09-002 - M402 AND M404 SYSTEM WIRING - DRN C.S. O'CONNELL - ISS 1.jpg",
           "M402 and M404 system wiring, 1968|1")]),
        ("A and B: the rework",
         "In January 1970 a draftsman with the initials DJG drew new plug connections for the 'M402A and M404A.' "
         "The A versions used a 22-pin connector and a panel status lamp, and the data sheet describes "
         "a 'unique solid-state audio switch' to insert the equalizer. "
         "The M404A outline drawing, February 1970, notes the cases were designed for side-by-side mounting. "
         "Then came the M402B, its schematic redrawn in 1971 by PHL. "
         "The B dropped the 60 hertz notch and the mid-low platform. It added presence cut as well as boost, "
         "and a high-pass filter to remove low frequency noise. "
         "Its brochure gives a second address: Ward-Beck Systems Inc., Larkin Street, Buffalo.",
         [("Modules/FILTERS/M402/1970 - 402-02-011 - M402A AND M404A EQUALIZER PLUG CONNECTIONS - DRN DJG - ISS 3.jpg",
           "M402A and M404A plug connections, drawn by DJG, 1970|3"),
          ("Modules/FILTERS/M402A/1968 - M402A - Ward Beck Systems M402A 1.jpg", "M402B effects equalizer brochure"),
          ("Modules/FILTERS/M402/1968 - M402 - wbs-m402b1.jpg", "M402B: HF, PRES and LF")]),
        ("Steps, not sweeps",
         "All of these were stepped: five presence frequencies, ten or eleven cut-off points, two decibels a click. "
         "Steps are precise and repeatable, and an operator could reset a show from notes. "
         "But if the problem sat at 3 kilohertz and the switch offered 2.5 or 3.4, you lived with it. "
         "In the May 1975 US price list the M402B and the M404A still sell for 415 dollars each.",
         [("Modules/FILTERS/M402B/1970 - M402B - file.jpg", "A row of M402B equalizers"),
          ("Modules/FILTERS/M402A/1968 - M402A - Ward Beck Systems M402A 2.jpg", "M402B curves: fixed steps"),
          ("ADVERTISEMENTS/NAB photos/1975 - PRICE LIST - PRICE LIST.jpg", "US price schedule, May 1975|8")]),
        ("1974: the knobs start to turn",
         "In July 1974 a draftsman with the initials DM drew the 4-126 equalizer filter board, the heart of the M462 equalizer. "
         "Episode two looked inside it. What matters here is the front panel. "
         "Every band has three controls, and none of them click: a frequency knob that sweeps continuously, "
         "a Q knob that sets how narrow the bell is, and a boost-cut knob worth 15 decibels either way. "
         "A pushbutton turns the high and low bands from peaking to shelving. "
         "That is what we now call a parametric equalizer: you choose the frequency, the width and the amount.",
         [("Modules/FILTERS/M462/1974 - M462 - 001.jpg", "M462 equalizer"),
          ("Modules/FILTERS/M462/1974 - M462 - 4-126-06-001 - FIMISH EQUALIZER FILTER.jpg", "4-126 equalizer filter board, 1974|7"),
          ("Modules/FILTERS/M462/1974 - M462 - P6 - Front Panel.jpg", "M462 front panel: FREQ, Q, BOOST/CUT")]),
        ("Three levels of equalizer",
         "Ward-Beck offered it at three levels. "
         "The M462A was the simplest: shelving lows and highs, and a sweeping mid with variable Q, "
         "'ideal for use in recording and production audio consoles in all but the most sophisticated systems.' "
         "The M462 put variable Q and peaking or shelving on all three bands. "
         "The M462B went to four bands, splitting the middle into two overlapping sections that reach from 100 hertz to 12.8 kilohertz. "
         "Its component layout is dated September 1974. "
         "A later Ward-Beck brochure says the B gives 'sophistication and flexibility not attainable from any other console channel equalizer "
         "at the marketplace,' with curves that 'exceed those of most graphic equalizers.'",
         [("Modules/FILTERS/M462A/1974 - M462A - wbsps - module - m462a equalizer 004.jpg", "M462A three-band equalizer"),
          ("Modules/FILTERS/M462B/1974 - M462B - wbsps - module - m462b equalizer 006.jpg", "M462B four-band equalizer"),
          ("Modules/FILTERS/M462B/19xx - M462B - Frequency Response Characteristics M462B Equalizer Module.jpg",
           "M462B mid-frequency curves")]),
        ("One filter, many modules",
         "The 4-126 board did not stay in one module. The same drawing turns up in the manuals for the M460 input modules "
         "and the M463 submaster, so the channel strip and the stand-alone equalizer shared one filter design. "
         "The stand-alone cards were made to be patched. A Ward-Beck console specification offers "
         "'patchable audio processing modules, up to a maximum of 12 devices,' in any mix of M462, M462A, M462B, M464, M466 and M467.",
         [("Modules/SUMMING/M463/1974 - 4-126-06-001 - 4-126 EQUALIZER FILTER COMPONENT ASSEMBLY - DRN DM - ISS 2.jpg",
           "4-126 equalizer filter, drawn by DM, 1974|7"),
          ("Modules/FILTERS/M464/19xx - M464 - DOC - WBS sales b.jpg", "Manual for the M462/A/B, M464, M466 and M467 modules")]),
        ("The M464: 18 decibels per octave",
         "The filter got its new card too. The M464 high-pass low-pass filter has a schematic dated November 1976 "
         "and a front panel drawn in February 1977. "
         "It keeps the 1968 slope, 18 decibels per octave, with eleven switched corner frequencies on each side: "
         "from 27 hertz for the low cut, and from 500 hertz to 15 kilohertz for the high cut. "
         "Each section now has its own insert pushbutton with an LED. "
         "Ward-Beck listed the uses plainly: simulating 'limited frequency program paths' such as telephone circuits, "
         "and rolling off rumble, hum or tape hiss.",
         [("Modules/FILTERS/M464/1976 - M464 - wbsps - module - m464 hp lp filters 002.jpg", "M464 high-pass low-pass filter"),
          ("Modules/FILTERS/M464/1977 - 464-01-001 - HIGH PASS - LOW PASS FILTER FUNCTIONAL DIAGRAM - DRN DNM - ISS 1.jpg",
           "M464 functional diagram, drawn by DNM, 1977|10"),
          ("Modules/FILTERS/M464/19xx - M464 - Frequency Response Characteristics M464 High-Pass Low-Pass Filter.jpg",
           "M464: eleven corners each side")]),
        ("The M472: a sweep in every channel",
         "In 1977 the L-series consoles needed an equalizer in every input. "
         "The M472 schematic is dated June 1977, drawn by MRW, and the functional diagram carries the engineering initials RKB. "
         "[ARCHIVIST: confirm RKB is Rodger K. Beck.] "
         "It is a smaller card than the M462: a high shelf with a fixed knee at 10 kilohertz, "
         "a peaking mid that sweeps from 400 to 6,400 hertz with a HIGH-LOW Q button, "
         "and a low shelf whose knee sweeps from 50 to 200 hertz. "
         "It plugs into the insert point of the M470 input module. "
         "The L2042 specification says each of the twenty inputs 'may be fitted' with one, "
         "and that it can be left out 'for reasons of economy.'",
         [("Modules/FILTERS/M472/1977 - 472-01-001 - EQUALIZER MODULE FUNCTIONAL DIAGRAM - DRN MRW - ENG RKB - ISS 3.jpg",
           "M472 functional diagram, DRN MRW, ENG RKB, 1977|10"),
          ("Modules/FILTERS/M472/1977 - M472 - Front Panel.jpg", "M472 front panel"),
          ("Modules/FILTERS/M472/19xx - M472 - DOC - L2042 - P07.jpg", "L2042 specification: 'M472 State Variable Equalizer'")]),
        ("Where they went",
         "The job records show where the 1970s equalizers went. "
         "CFTO's job 76045 used the M462, M462A and M464. "
         "The L2042, job 77012, and the L3242, job 77038, carried M472s, with M462s alongside. "
         "The Maryland Center for Public Broadcasting's L3242A, project 790236, used the M462, M462B, M464 and M472, "
         "and one of its drawings puts an M464 in the effects switcher. "
         "The cards kept working long after: TVOntario's M1204B in 1988 and CHIN Radio in 1990 both list the M462A.",
         [("Consoles/1970-1979/790236 - Maryland L3242A/1979 - 790236 - L3242A (2).jpg",
           "Maryland Center for Public Broadcasting, L3242A, project 790236, 1979|12"),
          ("Consoles/1970-1979/790236 - Maryland L3242A/1979 - 790236 - 790236-02-006 - FILTER EFFECTS SWITCHER INPUTS.jpg",
           "790236: M464 filter in the effects switcher"),
          ("Consoles/1970-1979/77012 - 04-002 L2042 layout iss 5/1977 - 77012-04-002 - WBS L2042 CONSOLE AUDIO CONSOLE LAYOUT - DRN DNW - ISS 3.jpg",
           "L2042 console layout, job 77012, 1977|10")]),
        ("Ward-Beck's word for it",
         "Ward-Beck rarely said 'parametric.' Its manuals and brochures say 'state variable equalizer,' "
         "after the filter circuit inside, and the LS series brochure calls them 'SVE equalizers.' "
         "The word does appear in the 1984 brochure for the ST2442 and ST3642 consoles: "
         "the M462 series is offered 'up to comprehensive four band parametric unit, featuring continuous resolution control of frequency, "
         "bandwidth, and amplitude.' By then the design was ten years old.",
         [("Modules/FILTERS/M464/19xx - M464 - DOC - 023.jpg", "ST2442/ST3642 brochure: 'four band parametric unit', 1984|17"),
          ("Modules/FILTERS/M462B/19xx - M462B - DOC - 025.jpg", "ST2442/ST3642 brochure: the M462A and M462B")]),
        ("Close: after the seventies",
         "The family kept going. By 1984 the M522 was the channel equalizer, with a button for Q instead of a knob. "
         "A note in the archive explains how to convert an older M462A into an M522, "
         "and says the converted card has 'the added advantage of adjustable, rather than fixed, Q control.' "
         "[ARCHIVIST: who wrote the M462A to M522 conversion note, and when.] "
         "Stereo versions followed: the M462C and M562C in 1985, the M472A in 1986, and the M922 in 1994. "
         "But the idea of a filter you could tune by ear, live, on a plug-in card, goes back to a board drawn in July 1974.",
         [("Modules/FILTERS/M462/1974 - M462 - convert M522.jpg", "'Converting an M462A Equalizer to an M522'"),
          ("Modules/FILTERS/M462C/1987 - M462C - M462C562C - P001 - Title Page.jpg", "M462C/M562C stereo equalizer manual"),
          ("Modules/FILTERS/M922/1994 - M922 - 3c47_3.jpg", "M922 stereo equalizer, 1994|27")]),
    ],
}

PULLS = {
    "Cold open": [("ADVERTISEMENTS/NAB photos", r"122029_0(19|20)")],
    "1968: the effects equalizer": ["Modules/FILTERS/M402", "Modules/FILTERS/M402A"],
    "Set it up": [("Modules/FILTERS/M402", r" - P[2-8]\.jpg$")],
    "The M404": ["Modules/FILTERS/M404", "Modules/FILTERS/M404A"],
    "Equalizers by the desk": [("ADVERTISEMENTS/NAB photos", r"122029_0(17|18|19)"), ("Modules/FILTERS/M404", r"SYSTEM WIRING")],
    "A and B": ["Modules/FILTERS/M402B", ("Modules/FILTERS/M402", r"^197[01] ")],
    "Steps, not sweeps": [("Modules/FILTERS/M402A", r"Ward Beck Systems M402A [12]"), ("ADVERTISEMENTS/NAB photos", r"PRICE LIST")],
    "1974": ["Modules/FILTERS/M462"],
    "Three levels": ["Modules/FILTERS/M462A", "Modules/FILTERS/M462B"],
    "One filter": [("Modules/SUMMING/M463", r"4-126"), ("Modules/INPUT-PRE-AMPS/M460M", r"4-126")],
    "The M464": ["Modules/FILTERS/M464"],
    "The M472": ["Modules/FILTERS/M472", "Consoles/1970-1979/77012 - 04-002 L2042 layout iss 5"],
    "Where they went": ["Consoles/1970-1979/790236 - Maryland L3242A", "Consoles/1970-1979/76045 - CFTO",
                        "Consoles/1970-1979/77038 - 04-001 L3242 layout iss 1"],
    "Ward-Beck's word": [("Modules/FILTERS/M464", r"DOC - 0(23|26)"), ("Modules/FILTERS/M462B", r"DOC - 025")],
    "Close": ["Modules/FILTERS/M522", "Modules/FILTERS/M522B", "Modules/FILTERS/M562C", "Modules/FILTERS/M472A",
              "Modules/FILTERS/M922"],
}

FILL = ["Modules/FILTERS/M462", "Modules/FILTERS/M464", "Modules/FILTERS/M402A", "Modules/FILTERS/M404A"]

CIRCUITS = [
    {
        "code": "M404",
        "title": "Inside the M404",
        "narration": "The M404 has three active sections: a low-noise preamplifier fed through a shielded input transformer, "
                     "the filter networks, and an integrated-circuit output amplifier with an actively balanced output. "
                     "The filters sit between them at unity gain, and a switch can take them out so the card works as a flat amplifier. "
                     "Each filter is built in two parts. A simple resistor and capacitor network gives the first 6 decibels per octave. "
                     "Then a pair of field-effect transistors forms a high-impedance isolation amplifier, "
                     "and positive feedback around it adds another 12 decibels per octave, for an 18 decibel per octave cut. "
                     "Only resistors are switched to change the frequency. "
                     "A diode protects the card if the 48 volt supply is connected backwards.",
        "sources": [
            "Modules/FILTERS/M404/1968 - M404 - P4.jpg.md",
            "Modules/FILTERS/M404/1968 - M404 - P5.jpg.md",
            "Modules/FILTERS/M404/1968 - M404 - P6.jpg.md",
        ],
        "pictures": [
            ["Modules/FILTERS/M404/1968 - M404 - 404-02-001.jpg", "M404 schematic, drawing 404-02-001, 1968|1"],
            ["Modules/FILTERS/M404/1968 - M404 - P6.jpg", "Circuit description page from the M404 manual"],
            ["Modules/FILTERS/M404/1968 - M404 - IMG_0224.jpg", "M404 boards opened out"],
        ],
    },
    {
        "code": "M464",
        "title": "Inside the M464",
        "narration": "In the M464 the signal enters a preamplifier trimmed for unity gain, then meets the low frequency cut. "
                     "An isolation amplifier feeds the first section of the high-pass filter, worth 6 decibels per octave, "
                     "and a second, 12 decibel section follows, for 18 in all. "
                     "A rotary switch picks one of eleven corner frequencies. "
                     "The low pass filter is built the same way, 6 plus 12, with its own eleven corners from 500 hertz to 15 kilohertz. "
                     "Two insert switches, each with an LED, put either filter in the path in any combination. "
                     "A separate output amplifier card gives an actively balanced output, "
                     "and transistors in the supply decoupling limit the current if a part fails.",
        "sources": [
            "Modules/FILTERS/M464/1976 - M464 - 06 - 2-1.jpg.md",
            "Modules/FILTERS/M464/1976 - M464 - 07 - 2-2.jpg.md",
        ],
        "pictures": [
            ["Modules/FILTERS/M464/1976 - M464 - DOC - 464-02-001 - HIGH PASS LOW PASS FILTER SCHEMATIC INISH TAAHMTA.jpg",
             "M464 schematic, drawing 464-02-001, 1976|9"],
            ["Modules/FILTERS/M464/1976 - M464 - 06 - 2-1.jpg", "Circuit description page from the M464 manual"],
            ["Modules/FILTERS/M464/1976 - M464 - wbsps - module - m464 hp lp filters 005.jpg", "The M464 out of its frame"],
        ],
    },
]
