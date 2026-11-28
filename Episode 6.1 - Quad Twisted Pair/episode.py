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
    'logline': "Four balanced pairs in one jacket. QTP was Ward-Beck's brilliant series of cabling and connecting products: RJ45 and DB25 breakout boards, a QTP version of the POD8A, an XLR encoder, a patchbay, and the RTO-144 that puts a classic Ward-Beck module on two RJ45 jacks.",
    'timeline': [
        (
            2015,
            'July 2015 inventory: 70 QTP-DB25 boards in bin BB3. POD8A distribution amplifier offered with a QTP rear panel.',
            'Products/PODS/POD8A/2015 - POD8A - 003B - POD8A QTP - Front Three Quarter.jpg',
        ),
        (
            2016,
            'April 2016: QTP-BAC encoder PCB, revision 17.1, drawn MPK.',
            'Github.WardBeckSystems/PHOTOS/Drawings/2016 - QTP-BAC - Encoder PCB - REV 17.1 - DRN MPK.png',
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
            "Look at standard Cat5 Ethernet cable. It contains four balanced twisted pairs. Why were we dragging four separate bulky XLR cables across a facility when one lightweight, inexpensive Cat5 cable could carry all four channels with zero interference? Simplicity is the ultimate sophistication.",
            [
                ('Products/RTO/RTO-144/19xx - RTO-144 - ISS1 PCB layout.jpg', 'RTO-144 board: the QTP-A and QTP-B jacks'),
            ],
        ),
        (
            'The QTP series  [ARCHIVIST: first QTP product and year]',
            "Ward-Beck launched the Quad Twisted Pair series: a complete ecosystem turning everyday network cable into professional broadcast audio snakes. [ARCHIVIST: first QTP product and release year.]",
            [
                ('Github.WardBeckSystems/PHOTOS/Drawings/19xx - QTP-PATCHBAY.png', 'QTP patchbay wiring'),
            ],
        ),
        (
            'The POD8A goes QTP',
            "The classic POD8A distribution unit received the QTP treatment: routing multiple stereo pairs in and out of standard RJ45 jacks with zero wiring mess.",
            [
                ('Products/PODS/POD8A/2015 - POD8A - 003B - POD8A QTP - Front Three Quarter.jpg', 'POD8A, QTP version'),
                ('Products/PODS/POD8A/2015 - POD8A - Information Sheet.jpg', 'POD8A information sheet'),
            ],
        ),
        (
            'From the XLR',
            "Breakout boxes that convert four XLRs to a single RJ45 jack in an ultra-rugged steel enclosure. Throw it on stage, plug in one Cat5, and your four-channel snake is done.",
            [
                ('Github.WardBeckSystems/PHOTOS/Drawings/2016 - QTP-BAC - Encoder PCB - REV 17.1 - DRN MPK.png', 'QTP-BAC encoder PCB, rev 17.1 · 2016|49'),
                ('PARTS/Footprints/Neutrik A - for QTP #footprint/QTP - Drawing+NC3FAH-0.pdf', 'Neutrik NC3FAH, marked for QTP'),
            ],
        ),
        (
            'Sun, sky, grass and earth  [ARCHIVIST: confirm the colour mapping]',
            "The color-coded pairs: Sun, sky, grass, and earth\u2014orange, blue, green, and brown. An intuitive, elegant wiring philosophy that made field setup foolproof.",
            [
                ('Github.WardBeckSystems/PHOTOS/Drawings/19xx - QTP-PATCHBAY.png', 'QTP patchbay: sun, sky, grass, earth'),
            ],
        ),
        (
            'The meters join the series',
            "QTP connectivity integrated directly into Ward-Beck's audio monitors, letting engineers patch multi-channel metering with a single click of an RJ45.",
            [
                ('Products/METERING/MLC8A/2018 - MLC8A - Rear.jpg', 'MLC8A rear: the DB25'),
                ('Products/METERING/AMS8-1/2014 - AMS8-1 - Information Sheet.jpg', 'AMS8-1 information sheet'),
            ],
        ),
        (
            'RTO-144: the classics on two jacks',
            "And one more thing: the RTO-144 breakout board! It allows you to take any classic vintage Ward-Beck console module and connect it instantly via two RJ45 jacks. Vintage analog royalty, brought seamlessly into the modern patchbay.",
            [
                ('Products/RTO/RTO-144/19xx - RTO-144 - REV 10.pdf', 'RTO-144 schematic, rev 10'),
                ('Products/RTO/RTO-144/2020 - RTO-144 - Dual M460A rack.jpg', 'RTO-144: dual M460A rack · 2020|53'),
            ],
        ),
        (
            'Close: copper, one more time',
            "Before the world went fully IP, QTP proved that copper could still be radically simplified, dramatically cheaper, and delightfully elegant.",
            [
                ('Products/PODS/POD8A/2015 - POD8A - 003B - POD8A QTP - Front Three Quarter.jpg', 'POD8A QTP'),
            ],
        ),
        (
            'End card',
            "Quad Twisted Pair: four channels, one cable, infinite possibilities.",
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
