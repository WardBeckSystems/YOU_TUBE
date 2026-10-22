"""Episode 2.2 draft: the preamp as a building block (M124, M600, M441, M460, M462, M470, M490, M520).

Same shape as build_series.EPISODES entries, plus PULLS, FILL and optional CIRCUITS.
Every picture path is relative to the archive root (2026/).
"""

EPISODE = {
    "num": 2.2,
    "title": "The Preamp: Building Blocks",
    "span": (1968, 1988),
    "runtime": "10 min",
    "logline": "One amplifier card in 1968, and twenty years of input channels built from the same parts: "
               "the M124, the M600, the M441, the M460 and its plug-in boards, the M462 that shares its filters, "
               "the M470, the M490 and the M520.",
    "timeline": [
        (1968, "M124 audio amplifier. 60-5 input transformer, gain strapped at the edge connector, active balanced output, 48 V. "
               "'An entire console system may be designed around the M124 plug-in card.'",
         "Modules/AMPLIFIERS/M124/1968 - M124 - Ward Beck Systems 124 spec sheet.jpg"),
        (1970, "M600 universal amplifier: 60-4 input and 70-3 output transformers, SA122 amplifier assembly.",
         "Modules/AMPLIFIERS/M600/1970 - M600 - 122-06-012 - AMPLIFIER ASSEMBLY COMPONENT LAYOUT.jpg"),
        (1970, "November: M441A input module schematic (441-02-002, drawn DJG). 60-9 transformer, IC preamp, discrete output pair.",
         "Modules/INPUT-PRE-AMPS/M441/1970 - 441-02-002 - M441A INPUT MODULE SCHEMATIC - DRN DJG.jpg"),
        (1973, "M441M channel amplifier: preamp board 181, booster board 182. Job 73050 (T1202) uses M441M inputs and M124 program amps.",
         "Consoles/1970-1979/73050 - T1202/1973 - 73050-02-001 - AUDIO CONSOLE INPUT & OUTPUT SCHEMATIC - DRN PC - ISS 1.jpeg"),
        (1974, "March: 4-110 preamp/high-pass board. July: 4-126 equalizer filter board, M460M input module, M462 equalizer. "
               "8-109 plug-in amplifier series (drawn GEB, engineer MRW).",
         "Modules/INPUT-PRE-AMPS/M460M/1974 - 4-110-02-001 - 4-110 PRE-AMP HP FILTER SCHEMATIC - DRN DM.jpg"),
        (1974, "M462B four-band equalizer on the 4-112 filter board. (One scan of its component layout reads 'M4626'.)",
         "Modules/FILTERS/M462B/M462B - P34 - Component Layout.jpg"),
        (1976, "M460A and M460B input modules: 4-110, 4-126 and 8-109 on a 4-136 motherboard, 41 x 360 x 165 mm, +25 V.",
         "Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - 4-136-06-002 - MOTHERBOARD LAYOUT GCALE.jpg"),
        (1977, "M470A input module: the same chain on one board, with an insert for the M472 equalizer.",
         "Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P19 - Schematic.jpg"),
        (1978, "M490A mic input module: fader on the card, CMOS channel switch, two series inserts for stereo consoles.",
         "Modules/INPUT-PRE-AMPS/M490/1978 - 490-01-001 - M490A MIC INPUT MODULE FUNCTIONAL DIAGRAM - DRN GEB - ENG GEB - ISS 3.jpg"),
        (1985, "M521 stereo input with SA14-075 preamp and SA14-077 control assemblies. M462C/M562C stereo EQ on the SA14-109 universal amplifier.",
         "Modules/INPUT-PRE-AMPS/M521/1985 - M521 - B 14-076-02-001 - SA14-076 STEREO CHANNEL AMPLIFIER - SCHEMATIC.jpg"),
        (1988, "M520A mono input: SA14-081 preamp subassembly, 30 dB sensitivity, insert for the M522 equalizer, same 1.60 x 14.15 x 6.50 inch card.",
         "Modules/INPUT-PRE-AMPS/M520/1988 - M520 - 14-081-02-001 - PREAMPLIFIER ASSEMBLY SCHEMATIC.jpg"),
    ],
    "beats": [
        ("Cold open: one card",
         "In 1968 Ward-Beck printed a sales sheet for one amplifier card, the M124. The last line makes a big promise. "
         "'An entire console system, monitor amplifiers excepted, may be designed around the M124 plug-in card.' "
         "That sounds like a sales line. It was the plan. "
         "This episode follows the preamp, the first amplifier a microphone meets, "
         "and shows how Ward-Beck kept building new consoles out of the same few blocks for twenty years.",
         [("Modules/AMPLIFIERS/M124/1968 - M124 - Ward Beck Systems 124 spec sheet.jpg",
           "M124 spec sheet, 45 Munham Gate, 1968|1: 'An entire console system ... may be designed around the M124 plug-in card'"),
          ("Modules/AMPLIFIERS/M124/1968 - M124 - wbsps - promo - m124 audio amp - front.jpg", "M124 audio amplifier promo sheet")]),
        ("The M124: one card, any job",
         "The M124 is a printed circuit card three and a half by five and a half inches. "
         "A specially designed input transformer, the type 60-5, sits on the card, so the same input could take a 37.5, 150 or 600 ohm source. "
         "Gain runs from 45 to 60 decibels, set by strapping on the edge connector, not inside the card. "
         "So any M124 could replace any other, 'without regard to function.' "
         "The output was actively balanced, with no output transformer, good for a watt into the line. "
         "It ran on 48 volts. Two drawings show the same card wired once as a microphone input and once as a line input.",
         [("Modules/AMPLIFIERS/M124/1968 - M124 - used as mic input.png", "M124 strapped as a microphone input, +48 V"),
          ("Modules/AMPLIFIERS/M124/1968 - M124 - used as line input.png", "The same card strapped as a line input"),
          ("PHOTOS/Drawings/1968 - 60-5 - INPUT TRANSFORMER TYPE 60-5 - CKD R. Bell - ISS 2.png", "60-5 input transformer, 1968|1")]),
        ("The transistors that stayed",
         "Read the M124 parts list and four transistor types do most of the work: the 2N3569, the 2N3645, the 2N2102 and the 2N4037. "
         "Two years later the M600 universal amplifier was built around its own amplifier assembly, and the same types appear on it again. "
         "The M600 went the other way on the output: a 60-4 transformer in, a 70-3 transformer out, and gain from 50 to 70 decibels set by one resistor. "
         "What matters here is that by 1970 Ward-Beck had an amplifier it trusted, and it kept that recipe.",
         [("Modules/AMPLIFIERS/M124/1968 - M124 - WARD-BECK M124 parts 1.jpg", "M124 parts list: 2N4401, 2N3569, 2N3645, 2N2102, 2N4037"),
          ("Modules/AMPLIFIERS/M600/1970 - M600 - 122-06-012 - AMPLIFIER ASSEMBLY COMPONENT LAYOUT.jpg", "SA122 amplifier assembly, M600, 1970|3"),
          ("Modules/AMPLIFIERS/M600/1970 - M600 - Ward Beck Systems M600.jpg", "M600 universal amplifier")]),
        ("The M441: a whole channel on a card",
         "The M124 was an amplifier. The M441 was a channel. "
         "The M441A schematic is dated November 1970. A sensitivity switch and a phase switch feed a 60-9 input transformer. "
         "Then something new for Ward-Beck: an integrated circuit as the preamplifier. "
         "But the output stage still uses the 2N2102 and 2N4037 pair, one half inverting, one half not, for an actively balanced output. "
         "The booster after the fader lives on its own drawing, board 182. The preamp is board 181. "
         "On the M441M of 1973, a Penny and Giles fader sits between the two, and the booster adds back 15 decibels.",
         [("Modules/INPUT-PRE-AMPS/M441/1970 - 441-02-002 - M441A INPUT MODULE SCHEMATIC - DRN DJG.jpg",
           "M441A input module schematic, drawn DJG, November 1970|3"),
          ("Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - wbsps - module - m441m pre-amp - front.jpg", "M441M channel amplifier"),
          ("Modules/INPUT-PRE-AMPS/M441/1971 - M441 - 181-02-001.jpg", "Board 181, the preamplifier")]),
        ("Job 73050: old and new in one desk",
         "In September 1973 the T1202 console, job 73050, shows both generations side by side. "
         "Every input is an M441M channel amplifier, feeding the mix buses at minus 10. "
         "After the two master faders sit two M124 cards, wired as program amplifiers on 48 volts, putting out plus 14. "
         "The card from 1968 had not been retired. It had found a new job. "
         "That's what 'without regard to function' meant in practice.",
         [("Consoles/1970-1979/73050 - T1202/1973 - 73050-02-001 - AUDIO CONSOLE INPUT & OUTPUT SCHEMATIC - DRN PC - ISS 1.jpeg",
           "Job 73050, T1202 input and output schematic: M441M in, M124 out, 1973|6"),
          ("Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - wbsps - module - m441m pre-amp - back.jpg", "M441M, rear")]),
        ("The 460: three boards and a motherboard",
         "In 1974 the input module changes shape. The M460 card is 41 millimetres wide and 360 tall, and it's a carrier. "
         "Plugged onto its motherboard are separate boards, each with its own drawing number. "
         "The 4-110 is the preamp and high-pass filter, drawn in March 1974: five discrete transistors working as an operational amplifier, "
         "30 decibels of sensitivity range, and a 12 decibel per octave high-pass that sweeps up to 250 hertz. "
         "The 4-126 is the equalizer filter board. And the 8-109 is the amplifier. "
         "The 4-110's own description says it was designed for the M460 and the M461 alike.",
         [("Modules/INPUT-PRE-AMPS/M460M/1974 - M460M - 460-01-028 - INPUT MODULE FUNCTIONAL DIAGRAM.jpg", "M460M input module functional diagram, 1974|7"),
          ("Modules/INPUT-PRE-AMPS/M460M/1974 - 4-110-02-001 - 4-110 PRE-AMP HP FILTER SCHEMATIC - DRN DM.jpg",
           "4-110 preamp / high-pass filter schematic, 8 March 1974|7"),
          ("Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P030 - 4-110 - 1-1.jpg", "'designed to be used as an internal component of the M460 and M461'")]),
        ("The 8-109: one amplifier everywhere",
         "The 8-109 is a small plug-in amplifier with an actively balanced output good for plus 30. "
         "It came in lettered versions, A through G, the gain changed by a few parts. "
         "Look at its parts list: 2N3569, 2N3645, 2N2102, 2N4037. The M124's transistors, six years later. "
         "Gerry Bell drew it. The archive finds it in the M460, M461 and M462, the M463 submasters, the M464 filter, the M465, "
         "the M466 and M467 dynamics cards, the M471, and the M497 masters. "
         "The dynamics cards carry the same booster.",
         [("Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - 8-109-06-001 - BOOSTER AMPLIFIER.jpg", "8-109 booster amplifier, drawn GEB, engineer MRW"),
          ("Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P022 - 8-109-2-1.jpg", "8-109 parts list: PN3569, PN3645, 2N2102, 2N4037"),
          ("Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - P019 - 8-109-1-1.jpg", "'utilized as an internal component within various WBS series of audio console modules'")]),
        ("Same filters: the M460 and the M462",
         "In 1974 Ward-Beck also sold the M462, an equalizer in its own short module. "
         "Open its manual next to the M460M manual and the circuit descriptions match almost word for word. "
         "The preamp output feeds 'the first of four cascaded summing amplifiers', which mix the signal with correction signals "
         "'derived from the outputs of the 4-126 filter networks.' Same board, same drawing number. "
         "Same bands: highs from 1.6 to 25 kilohertz, lows from 25 to 400 hertz, 15 decibels either way. Same 8-109 on the output. "
         "The M462 is the M460's equalizer, unplugged from the channel.",
         [("Modules/FILTERS/M462/19xx - M462 - DOC - what a module looks like.jpg", "M462 front panel"),
          ("Modules/INPUT-PRE-AMPS/M460M/1974 - M460M - P007 - 2-1.jpg", "M460M circuit description: '... derived from the outputs of the 4-126 filter networks'"),
          ("Modules/FILTERS/M462/1974 - M462 - 562 - P004 - 2-1.jpg", "M462 circuit description: the same words"),
          ("Modules/FILTERS/M462/1974 - M462 - 4-126-06-001 - FIMISH EQUALIZER FILTER.jpg", "4-126 equalizer filter component assembly, July 1974|7")]),
        ("One filter board, many modules",
         "The 4-126 shows up in more places than the EQ module. The archive finds it in the M460, M460A, B, L and M, "
         "in the M462 and M462A, and in the M463 submasters. "
         "When a four-band version was wanted, the M462B, the recipe stayed and only the filter board changed: "
         "the 4-112, with two mid bands in place of one, feeding the same four summing amplifiers and the same 8-109. "
         "The M462 manual says the module was designed for consoles using the M460, M470 and M490 families. "
         "Its 500-series twin, the M562, is electrically identical. Only the panel colour and knobs differ.",
         [("Modules/FILTERS/M462B/M462B - P34 - Component Layout.jpg", "M462B equalizer component layout, 4-111 (OCR once read the model as 'M4626')"),
          ("Modules/FILTERS/M462B/1974 - M462B - P39 - EQ Filter Layout.jpg", "4-112 four-band filter board, M462B"),
          ("Modules/FILTERS/M462/1974 - M462 - 562 - P002 - 1-1.jpg", "M462/M562: 'The electrical and mechanical parameters of both modules are identical'")]),
        ("The 470: the same recipe on one board",
         "In 1977 the M470A folds the blocks back onto a single board. The order of the chain doesn't change. "
         "Input transformer. A preamplifier of five transistors, Q1 through Q5, with a 30 decibel sensitivity range. "
         "An insert point for the M472 equalizer. A 12 decibel per octave high-pass, now on pushbuttons: 70, 100 or 150 hertz. "
         "Then the fader, and a booster at 15 decibels, "
         "which the manual says 'recovers the loss incurred with the fader placed in its nominal 15 dB in-hand position.' "
         "The outputs are current sources feeding summing buses. Same 360 millimetre card.",
         [("Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P06 - 2-1.jpg", "M470A circuit description, May 1977|10"),
          ("Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - Input Module Side 3.jpg", "M470A input modules, one board each"),
          ("Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P19 - Schematic.jpg", "M470A schematic")]),
        ("The 490: the fader moves onto the card",
         "A year later the M490A mic input brings the fader inside the module: a Penny and Giles slide attenuator on the card itself. "
         "The preamp is seven transistors and an IC, with a 30 decibel sensitivity trim beside the input buttons. "
         "Channel on and off is not a relay or a switch contact in the audio. It's a CMOS analog switch with more than 100 decibels of isolation, "
         "held by a CMOS flip-flop that also takes remote commands. "
         "Two inserts in series let a mono channel carry a left and a right processor in the R1200 and R2000 consoles. "
         "Same card size again.",
         [("Modules/INPUT-PRE-AMPS/M490/1978 - 490-01-001 - M490A MIC INPUT MODULE FUNCTIONAL DIAGRAM - DRN GEB - ENG GEB - ISS 3.jpg",
           "M490A mic input functional diagram, drawn and engineered GEB, 1978|11"),
          ("Modules/INPUT-PRE-AMPS/M490A/1978 - M490A - wbsps - module - M490A 001.jpg", "M490A with its slide attenuator on the card"),
          ("Modules/INPUT-PRE-AMPS/M490A/1978 - M490A - 007.jpg", "M490A circuit description: two series-connected insert points")]),
        ("The iron: the 60 family",
         "Through all of this the first part a microphone met stayed a Ward-Beck transformer. "
         "The type numbers tell the story: 60-5 in the M124, 60-4 in the M600, 60-9 in the M441M, 60-11 in the M460M. "
         "Then the 60-12, which the archive finds in the M470A, the later M490s and the M520A. "
         "The manuals keep the same rule: the microphone input looks 'substantially higher' than the 150 ohm source, "
         "and the line input bridges at 20 or 30 thousand ohms. "
         "[ARCHIVIST: who wound the 60-n transformers, in house or by a supplier, and when each type first went into production.]",
         [("PHOTOS/Drawings/1968 - 60-9 - 60-9 INPUT TRANSFORMER - ISS 2.png", "60-9 input transformer (M441M)"),
          ("PHOTOS/Drawings/1983 - B 60-11 - 60-11 INPUT TRANSFORMER - DRN GEB - ENG GEB - ISS 2.png", "60-11 input transformer, issue 2, 1983|16"),
          ("PHOTOS/Drawings/1990 - B 60-12 - 60-12 INPUT TRANSFORMER - DRN GEB - ENG GEB - ISS 2.png", "60-12 input transformer, issue 2, 1990|23")]),
        ("The 500s: subassemblies come back",
         "In the eighties the plug-in boards return, now with SA14 numbers. "
         "The M520A mono input carries the SA14-081 preamplifier subassembly: the low-noise preamp, the switched high-pass, and a phantom power button. "
         "Its sensitivity control still covers 30 decibels. Its output still goes to an equalizer insert, this time for the M522, "
         "'located above and inline with the input module.' "
         "The SA14-077 control assembly is shared by the M520, the M521 and the M523. The SA14-075 stereo preamp serves the M521 and the M471. "
         "And the manual calls the card 'a standard WBS module size': 1.60 inches by 14.15 by 6.50. The M460A's size, twelve years on.",
         [("Modules/INPUT-PRE-AMPS/M520/1988 - M520 - 14-081-02-001 - PREAMPLIFIER ASSEMBLY SCHEMATIC.jpg", "SA14-081 preamplifier assembly, M520"),
          ("Modules/INPUT-PRE-AMPS/M520A/1988 - M520A - M520A_Page_14.jpg", "M520A circuit description: the SA14-081 subassembly, 1988|21"),
          ("Modules/INPUT-PRE-AMPS/M521A/1982 - M521A - B 14-075-02-001 - SA14-075 - STEREO PREAMPLIFIER ASSEMBLY - SCHEMATIC.jpg",
           "SA14-075 stereo preamplifier assembly")]),
        ("An hour on the bench: M462A to M522",
         "One page in the archive proves the blocks really were blocks. It's a note on converting an old M462A equalizer into an M522. "
         "Step one: 'Remove the 8-109A output amplifier board. No longer used.' Cut two traces, add three jumpers, change four resistors, "
         "swap the LM301 op-amps for LM201s if you're rebuilding. About an hour. "
         "The note says the modified M462A 'performs as well as the newer 522 equalizer, with the added advantage of adjustable, rather than fixed, Q.' "
         "Then relabel it. "
         "[ARCHIVIST: who wrote this conversion note, and when.]",
         [("Modules/FILTERS/M462/1974 - M462 - convert M522.jpg", "'Converting an M462A equalizer to an M522'"),
          ("Modules/FILTERS/M462/1974 - M462 - to M522 b.jpg", "'1) Remove the 8-109A output amplifier board.'")]),
        ("Close: the recipe",
         "Put the drawings in a row and the recipe barely moves in twenty years. "
         "A Ward-Beck transformer. A preamp with about 30 decibels of range. A 12 decibel per octave high-pass. "
         "An insert for an equalizer that might live on the channel or in the module above it. A fader. "
         "A 15 decibel booster to win back the fader's loss. An actively balanced output. "
         "The switching went solid state, but you can still pull an M460 from a 1976 desk, "
         "put it in a wooden box, and use it again. Or rack two M460As side by side behind a new front panel.",
         [("Consoles/1970-1979/76042 - Mobile Audio Console/1976 - 76042 - Mobile Audio Console.jpg", "Mobile audio console, WBS model 76042, 1976|9"),
          ("Modules/INPUT-PRE-AMPS/M460/1976 - M460 - Racked - 1.jpg", "Four M460 input modules, racked"),
          ("Products/RTO/RTO-144/2020 - RTO-144 - Dual M460A rack.jpg", "Dual M460A in an RTO rack, 2020|53"),
          ("Modules/INPUT-PRE-AMPS/M460A/1976 - M460A - IMG_4064.jpg", "M460A input module")]),
    ],
}

# Extra archive material per beat (beat-title prefix -> folder specs), as in build_series.PULLS[n].
PULLS = {
    "Cold open": ["Modules/AMPLIFIERS/M124"],
    "The M124": ["Modules/AMPLIFIERS/M124", ("PHOTOS/Drawings", r" - 60-5 "), ("Modules/AMPLIFIERS/M411", r"turn table")],
    "The transistors": ["Modules/AMPLIFIERS/M600", ("Modules/AMPLIFIERS/M124", r"parts|recap")],
    "The M441": ["Modules/INPUT-PRE-AMPS/M441", "Modules/INPUT-PRE-AMPS/M441M", "Modules/INPUT-PRE-AMPS/M441F"],
    "Job 73050": ["Consoles/1970-1979/73050 - T1202"],
    "The 460": ["Modules/INPUT-PRE-AMPS/M460", "Modules/INPUT-PRE-AMPS/M460M", ("Modules/INPUT-PRE-AMPS/M460B", r"4-110|4-136")],
    "The 8-109": [("Modules/INPUT-PRE-AMPS/M460A", r"8-109"), ("Modules/INPUT-PRE-AMPS/M460M", r"8-109"),
                  ("Modules/FILTERS/M462", r"8-109")],
    "Same filters": [("Modules/FILTERS/M462", r"4-126|462-0|wbsps"), ("Modules/INPUT-PRE-AMPS/M460M", r"4-126"),
                     ("Modules/INPUT-PRE-AMPS/M460A", r"4-126")],
    "One filter board": ["Modules/FILTERS/M462B", "Modules/FILTERS/M462A"],
    "The 470": ["Modules/INPUT-PRE-AMPS/M470A", "Modules/INPUT-PRE-AMPS/M470"],
    "The 490": ["Modules/INPUT-PRE-AMPS/M490A", "Modules/INPUT-PRE-AMPS/M490"],
    "The iron": [("PHOTOS/Drawings", r" - (B \d+ - )?60-(4|5|9|11|12) "), ("Modules/AMPLIFIERS/M600", r"60-4")],
    "The 500s": ["Modules/INPUT-PRE-AMPS/M520", "Modules/INPUT-PRE-AMPS/M520A", "Modules/INPUT-PRE-AMPS/M521",
                 ("Modules/INPUT-PRE-AMPS/M521A", r"14-07")],
    "An hour on the bench": [("Modules/FILTERS/M462", r"M522"), "Modules/FILTERS/M522"],
    "Close": [("Modules/INPUT-PRE-AMPS/M460", r"Racked - \d\.jpg"), "Modules/INPUT-PRE-AMPS/M460A"],
}

# General fill for short beats, as in build_series.FILL[n].
FILL = ["Modules/INPUT-PRE-AMPS/M460A", "Modules/INPUT-PRE-AMPS/M470A", "Modules/FILTERS/M462"]

# "Inside the ..." beats from Ward-Beck's own CIRCUIT DESCRIPTION pages, for modules not yet in circuits.json.
CIRCUITS = [
    {
        "code": "M441M",
        "cut": True,      # held back to keep the episode near ten minutes
        "title": "Inside the M441M",
        "narration": "The M441M channel amplifier puts a whole console input on one short card, with the fader outside it. "
                     "A rotary sensitivity switch does two jobs at once: it picks an input pad and sets the preamplifier's feedback, "
                     "so signal to noise improves as sensitivity comes down. Microphones from minus 70 to minus 20 and lines up to plus 8 all leave at minus 10. "
                     "The signal passes the phase switch into the input transformer, then an integrated-circuit preamplifier, "
                     "with diodes guarding it against overload. A second section rolls off everything above about 30 kilohertz at 12 decibels per octave. "
                     "Two output halves, one inverting and one not, give an actively balanced feed to a Penny and Giles fader. "
                     "After the fader, a cross-coupled booster on board 182 adds 15 decibels and drives foldback, reverb send and the channel-on switch. "
                     "It all runs from 48 volts.",
        "sources": ["Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - Channel Amplifier (2).pdf.md"],
        "pictures": [
            ["Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - schematic3_assembled.jpg", "M441M schematic"],
            ["Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - vint P1.jpg", "M441M channel amplifier manual, 1973|6"],
            ["Modules/INPUT-PRE-AMPS/M441M/1973 - M441M - wbsps - module - m441m PreAmp 001.jpg", "The M441M module"],
        ],
    },
    {
        "code": "M470A",
        "title": "Inside the M470A",
        "narration": "The M470A is a complete input channel except for two things: the fader and an optional external equalizer. "
                     "Interlocked buttons choose one line or two microphones, and a fourth adds a 20 decibel pad. "
                     "Every input is transformer coupled. The line position bridges the source at 30 thousand ohms. "
                     "Five transistors form the preamplifier, with a sensitivity control covering 30 decibels. "
                     "The signal then leaves the card and comes back, an insert point for the M472 equalizer, "
                     "before a 12 decibel per octave high-pass at 70, 100 or 150 hertz. "
                     "An actively balanced output stage feeds the phase switch and a balanced insert. "
                     "A comparator lights a peak lamp at a level set from outside the module. "
                     "After the fader, a 15 decibel booster feeds a direct output and, through 30 thousand ohm current sources, "
                     "the master, submaster, solo and four auxiliary buses. Q10 and Q11 drop the 25 volt supply to a quiet 20.",
        "sources": ["Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P06 - 2-1.jpg.md",
                    "Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P07 - 2-2.jpg.md",
                    "Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P08 - 2-3.jpg.md",
                    "Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P05 - 1-1.jpg.md"],
        "pictures": [
            ["Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P06 - 2-1.jpg", "M470A circuit description, page 2-1"],
            ["Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - P19 - Schematic.jpg", "M470A schematic"],
            ["Modules/INPUT-PRE-AMPS/M470A/1977 - M470A - Input Module Front.jpg", "The M470A module"],
        ],
    },
    {
        "code": "M520A",
        "cut": True,      # held back to keep the episode near ten minutes
        "title": "Inside the M520A",
        "narration": "The M520A mono input was built for the ST consoles, and it reports almost everything it does to the console's computer. "
                     "Two microphones and two lines come in, chosen by A and B and mic or line buttons that each carry a sense contact for muting and machine control. "
                     "48 volt phantom power can be sent down the microphone line, and a 20 decibel pad switched in. "
                     "Everything passes through the input transformer to the SA14-081 preamplifier subassembly, "
                     "which holds the low-noise preamp, the switched high-pass filter and the phantom switch. "
                     "Its sensitivity control covers 30 decibels. Its output goes to the insert for an M522 equalizer. "
                     "Field-effect transistors switch the channel on, a Penny and Giles fader follows, and a booster feeds pan, direct outputs and auxiliaries. "
                     "Comparators light green above 0 dBm and red near plus 22. An active decoupler drops the 25 volt rails to 18.",
        "sources": ["Modules/INPUT-PRE-AMPS/M520A/1988 - M520A - file.pdf.md",
                    "Modules/INPUT-PRE-AMPS/M520A/1988 - M520A - M520A_Page_13.jpg.md",
                    "Modules/INPUT-PRE-AMPS/M520A/1988 - M520A - M520A_Page_14.jpg.md"],
        "pictures": [
            ["Modules/INPUT-PRE-AMPS/M520A/1988 - M520A - M520A_Page_13.jpg", "M520A circuit description"],
            ["Modules/INPUT-PRE-AMPS/M520/1988 - M520 - B 520-01-001 - M520 MONO INPUT MODULE - FUNCTIONAL.jpg", "M520 mono input module functional"],
            ["Modules/INPUT-PRE-AMPS/M520A/1988 - M520A - IMG_3420.jpg", "The M520A module"],
        ],
    },
]
