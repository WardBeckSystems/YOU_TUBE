"""Episode 6.1: Quad Twisted Pair. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it.

Sources: PARTS.md (QTP PCB group, 2015 inventory), the QTP-BAC and QTP-PATCHBAY drawings (PHOTOS/Drawings), the POD8A QTP
version (Products/PODS/POD8A), the 2018 AMS8-1 MKIII and MLC8A manuals ("Ward-Beck's QTP series of cabling and connecting
products"), and the RTO-144 (Products/RTO/RTO-144). The archive has no QTP catalogue page yet: [ARCHIVIST] marks what to confirm."""

EPISODE = {
    'num': 6.1,
    'title': 'Quad Twisted Pair',
    'span': (2015, 2020),
    'runtime': '6 min',
    'logline': ('Four balanced pairs in one jacket. QTP was Ward-Beck\'s series of cabling and connecting products: '
                'RJ45 and DB25 boards, a QTP version of the POD8A, an XLR encoder, a patchbay, and the RTO-144 that '
                'puts a classic Ward-Beck module on two RJ45 jacks.'),
    'timeline': [
        (
            2015,
            'July 2015 inventory: 70 QTP-DB25 boards in bin BB3. POD8A distribution amplifier offered with a QTP rear panel.',
            'Products/PODS/POD8A/2015 - POD8A - 003B - POD8A QTP - Front Three Quarter.jpg',
        ),
        (
            2016,
            'April 2016: QTP-BAC encoder PCB, revision 17.1, drawn MPK.',
            'PHOTOS/Drawings/2016 - QTP-BAC - Encoder PCB - REV 17.1 - DRN MPK.png',
        ),
        (
            2018,
            ('AMS8-1 MKIII and MLC8A manuals: the analog output moves to a DB25, Tascam pinout, "compatible with '
             'Ward-Beck\'s QTP series of cabling and connecting products".'),
            'Products/METERING/MLC8A/2018 - MLC8A - Rear.jpg',
        ),
        (
            2020,
            'RTO-144: QTP-A and QTP-B RJ45 jacks, four balanced pairs each, with 48 V phantom switching. Dual M460A rack.',
            'Products/RTO/RTO-144/2020 - RTO-144 - Dual M460A rack.jpg',
        ),
    ],
    'beats': [
        (
            'Cold open: four pairs in one jacket',
            ('Look inside a network cable and you find four twisted pairs. Ethernet uses them for data. But a twisted '
             'pair is also exactly what a balanced audio line has always been. Ward-Beck saw a cable that was cheap, '
             'everywhere and already in the walls, and four audio circuits in every run. It called the idea QTP: quad '
             'twisted pair.'),
            [
                ('Products/RTO/RTO-144/19xx - RTO-144 - ISS1 PCB layout.jpg', 'RTO-144 board: the QTP-A and QTP-B jacks'),
            ],
        ),
        (
            'The QTP series  [ARCHIVIST: first QTP product and year]',
            ('QTP was never one product. The manuals call it a series of cabling and connecting products: small boards '
             'and panels that move audio between the connectors a studio already has and the four pairs of an RJ45. '
             'The parts list has a whole group of them. The QTP-DB25 boards come in male, female and Y versions, and '
             'in July 2015 the inventory counted seventy in one bin.'),
            [
                ('PHOTOS/Drawings/19xx - QTP-PATCHBAY.png', 'QTP patchbay wiring'),
            ],
        ),
        (
            'The POD8A goes QTP',
            ('The POD8A, a distribution amplifier from 2015, came with a choice of rear panels: terminal blocks, XLRs, '
             'or QTP. Same amplifier inside, and the outputs leave on twisted-pair cable instead of a loom of '
             'individual lines.'),
            [
                ('Products/PODS/POD8A/2015 - POD8A - 003B - POD8A QTP - Front Three Quarter.jpg', 'POD8A, QTP version'),
                ('Products/PODS/POD8A/2015 - POD8A - Information Sheet.jpg', 'POD8A information sheet'),
            ],
        ),
        (
            'From the XLR',
            ('Most microphones and most patch points still end in an XLR. The QTP-BAC encoder board, revision 17.1, '
             'drawn in April 2016, is where an XLR meets the pairs. The connector drawings in the parts library are '
             'marked QTP too: a Neutrik female and male, chosen for the job.'),
            [
                ('PHOTOS/Drawings/2016 - QTP-BAC - Encoder PCB - REV 17.1 - DRN MPK.png', 'QTP-BAC encoder PCB, rev 17.1 · 2016|49'),
                ('PARTS/Footprints/Neutrik A - for QTP #footprint/QTP - Drawing+NC3FAH-0.pdf', 'Neutrik NC3FAH, marked for QTP'),
            ],
        ),
        (
            'Sun, sky, grass and earth  [ARCHIVIST: confirm the colour mapping]',
            ('Four pairs need four names you can say across a room. On the QTP patchbay drawing they are sun, sky, grass '
             'and earth, each with a top and a bottom, a plus and a minus. Orange, blue, green and brown: the colours of the '
             'cable\'s own pairs, so an engineer can trace a signal without a pinout card.'),
            [
                ('PHOTOS/Drawings/19xx - QTP-PATCHBAY.png', 'QTP patchbay: sun, sky, grass, earth'),
            ],
        ),
        (
            'The meters join the series',
            ('By 2018 the rest of the catalogue was being redesigned around it. The AMS8-1 MKIII monitor and the MLC8A '
             'level controller moved their analog outputs to a DB25 with the Tascam pinout, and the manuals say why: '
             'it is now compatible with Ward-Beck\'s QTP series. One DB25, eight channels, two RJ45s away from the rest '
             'of the plant.'),
            [
                ('Products/METERING/MLC8A/2018 - MLC8A - Rear.jpg', 'MLC8A rear: the DB25'),
                ('Products/METERING/AMS8-1/2014 - AMS8-1 - Information Sheet.jpg', 'AMS8-1 information sheet'),
            ],
        ),
        (
            'RTO-144: the classics on two jacks',
            ('The last QTP board in the archive looks back. The RTO-144 carries two RJ45 jacks, QTP-A and QTP-B, four '
             'balanced pairs on each, and a switch for 48 volt phantom power. A connection wizard maps the pins of a '
             'classic module, an M470A line in, mic in, insert and direct out, onto those eight pairs. In 2020 it is '
             'in a rack with two M460A input modules, Ward-Beck modules from 1974 on network cable.'),
            [
                ('Products/RTO/RTO-144/19xx - RTO-144 - REV 10.pdf', 'RTO-144 schematic, rev 10'),
                ('Products/RTO/RTO-144/2020 - RTO-144 - Dual M460A rack.jpg', 'RTO-144: dual M460A rack · 2020|53'),
            ],
        ),
        (
            'Close: copper, one more time',
            ('While the preMO put the microphone on the network, QTP kept the twisted pair. It used the same cable '
             'as the network, but the signal on it was still analog. Both ideas came from the same company in the '
             'same few years.'),
            [
                ('Products/PODS/POD8A/2015 - POD8A - 003B - POD8A QTP - Front Three Quarter.jpg', 'POD8A QTP'),
            ],
        ),
        (
            'End card',
            ('This series is built from the Ward-Beck Systems archive. Drawings, manuals, ads and photos: '
             'WBSps.ca. If you have a Ward-Beck console, module or document, get in touch so it can go in the '
             'archive.'),
            [],
        ),
    ],
}

PULLS = {
    'RTO-144': ['Products/RTO/RTO-144'],
    'From the XLR': ['PARTS/Footprints/Neutrik A - for QTP #footprint', 'PARTS/Footprints/Assman RJ45 Connector #footprint'],
    'The meters': ['Products/METERING/AMS8-1', 'Products/METERING/MLC8A'],
}

FILL = ['Products/PODS/POD8A', 'Products/RTO/RTO-144']

CIRCUITS = []
