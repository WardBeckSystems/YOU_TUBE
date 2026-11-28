"""Episode 6: Ten Years Early: preMO and the Network. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 6,
    'title': 'Ten Years Early: preMO and the Network',
    'span': (2013, 2021),
    'runtime': '10 min',
    'logline': "Mic in, multicast out. From the first RAVENNA and AES67 meters to the preMO-A1 network microphone preamp at NAB 2017 and the preMO-221 and 222 in 2021: Ward-Beck put the microphone on the network a decade before the rest of the industry even understood the problem.",
    'timeline': [
        (
            2013,
            ('AES67 published by the Audio Engineering Society: interoperable audio over IP, built on RAVENNA '
             'and its peers.'),
            None,
        ),
        (
            2014,
            ('First Ward-Beck network products: 32ME-N, 16 AES3 to and 16 from an AES67 network with 32 '
             'meters. AMS8-1AN.'),
            'Products/RAVENNA AES67/32ME-N/2014 - 32ME-N - Information Sheet.jpg',
        ),
        (
            2016,
            'AMS2-N networked monitor: RAVENNA and AES inputs, 1RU, manual dated August 2016.',
            'Products/RAVENNA AES67/AMS2-N/2016 - AMS2-N - Information Sheet.jpg',
        ),
        (
            2017,
            ('NAB 2017: preMO-A1 remote microphone preamp for RAVENNA / AES67 networks, powered over Ethernet. '
             'Rack built with an AMS2 and a PoE switch.'),
            'Github.WardBeckSystems/DOCUMENTS/WBS.NAB - 2017 - Rack layout images/Merchandise 1 - PREmo/19xx - DOC - IMG_9780.jpg',
        ),
        (
            2017,
            ('SMPTE publishes ST 2110 for professional media over IP; preMO-A1 later gains NMOS discovery and '
             'ST 2110-30 operability.'),
            'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Information Sheet.jpg',
        ),
        (
            2018,
            'MLC8-N: eight-channel level controller and on-ramp onto a RAVENNA / AES67 network.',
            'Products/RAVENNA AES67/MLC8-N/2018 - MLC8-N - Three Quarter.jpg',
        ),
        (
            2021,
            ('preMO-221 and preMO-222: AES67/70 and SMPTE 2110 dual microphone preamps, with a GPIO option. '
             'AMS222 networked monitor.'),
            'Products/RAVENNA AES67/preMO-222/19xx - preMO-222 - Information Sheet.jpg',
        ),
        (
            2021,
            'January 2021: Ward-Beck announces it will cease manufacturing.',
            None,
        ),
    ],
    'beats': [
        (
            'Cold open: mic in, multicast out',
            "Look at the way broadcast audio had been done for fifty years: miles of thick, heavy copper snake cables, point-to-point hum, ground loops. It was slow. It was heavy. It was completely outdated. We asked a simple question: what if the microphone plugged directly into the network? Mic in, multicast out. Boom.",
            [
                (
                    'Github.WardBeckSystems/DOCUMENTS/WBS.NAB - 2017 - Rack layout images/Merchandise 1 - PREmo/19xx - DOC - IMG_9780.jpg',
                    'NAB 2017 rack: AMS2 and PoE switch',
                ),
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'preMO-A1',
                ),
            ],
        ),
        (
            'On the network: RAVENNA and AES67',
            "In 2013, Audio over IP was just emerging. Ward-Beck didn't wait for proprietary walled gardens\u2014they jumped straight onto open standards: RAVENNA and AES67. Gigabit Ethernet routing with microsecond timing.",
            [
                (
                    'Products/RAVENNA AES67/AMS8-1AN/2014 - AMS8-1AN - 002 - AMS8-1AN Three Quarter.jpg',
                    'AMS8-1AN, 2014',
                ),
                (
                    'Products/RAVENNA AES67/AMS2-N/2016 - AMS2-N - Front Three Quarter.jpg',
                    'AMS2-N',
                ),
            ],
        ),
        (
            'The first network products',
            "The first products were network audio monitors and metering bridges. Connect an RJ45 Ethernet cable, and instantly monitor hundreds of uncompressed audio streams floating across the IP network.",
            [
                (
                    'Products/RAVENNA AES67/32ME-N/2014 - 32ME-N - Information Sheet.jpg',
                    '32ME-N information sheet',
                ),
                (
                    'Products/RAVENNA AES67/AMS2-N/2016 - AMS2-N - Information Sheet.jpg',
                    'AMS2-N information sheet',
                ),
                (
                    'Products/RAVENNA AES67/MLC8-N/2018 - MLC8-N - Three Quarter.jpg',
                    'MLC8-N',
                ),
            ],
        ),
        (
            'preMO-A1: the microphone on the network',
            "At NAB 2017, Ward-Beck dropped a bombshell: the preMO-A1. A broadcast-grade remote microphone preamplifier that converted analog mic signals right at the source and streamed AES67 multicast packets directly onto the plant network.",
            [
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Information Sheet.jpg',
                    'preMO-A1 information sheet',
                ),
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'preMO-A1, issue 1',
                ),
            ],
        ),
        (
            'Inside the preMO-A1',
            "Inside the preMO-A1: pristine ultra-low-noise analog front-ends, high-end 24-bit converters, and dual redundant Gigabit Ethernet ports running Power over Ethernet. No wall warts. No noise. Pure digital perfection.",
            [
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Information Sheet.jpg',
                    'preMO-A1 specifications',
                ),
                (
                    'Products/RAVENNA AES67/preMO-A1/2021 - preMO-A1 - Front panel screen.jpg',
                    'preMO-A1 screen: mic to headphones, input mute, 2021|54',
                ),
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'AES67 jack, PoE, updates port',
                ),
            ],
        ),
        (
            'Why the preamp belongs at the microphone',
            "Why run 500 feet of fragile, low-level analog microphone cable across a stadium? Amplify and digitize the signal two inches from the capsule, and send digital packets over fiber or Cat5. The physics are undeniable. It's simply better.",
            [
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'preMO-A1: XLR in, AES67 out',
                ),
            ],
        ),
        (
            'preMO-221 and preMO-222',
            "In 2021, the family expanded with the preMO-221 and preMO-222. Sleek tabletop announcer turrets and remote preamps with remote web control and GPIO integration.",
            [
                (
                    'Products/RAVENNA AES67/preMO-221/19xx - preMO-221 - Information Sheet.jpg',
                    'preMO-221',
                ),
                (
                    'Products/RAVENNA AES67/preMO-222/19xx - preMO-222 - Information Sheet.jpg',
                    'preMO-222',
                ),
                (
                    'Products/RAVENNA AES67/preMO-221/19xx - preMO-221 - +GPIO option for PreMo-221 and PreMo-222.jpg',
                    'GPIO option and touch switches',
                ),
            ],
        ),
        (
            'From turret to touch switch',
            "Replacing clunky mechanical pushbuttons with sleek capacitive touch switches and OLED displays. A modern, intuitive interface designed for the next century of broadcasting.",
            [
                (
                    'Products/RAVENNA AES67/preMO-221/19xx - preMO-221 - +GPIO option for PreMo-221 and PreMo-222.jpg',
                    '+GPIO switches, red/green or red/blue',
                ),
            ],
        ),
        (
            'AMS222: the monitor joins them',
            "The AMS222 brought AES67 network monitoring into the same sleek form factor. Hear any multicast stream anywhere on your campus with zero latency.",
            [
                (
                    'Products/RAVENNA AES67/AMS222/19xx - AMS222 - Information Sheet.jpg',
                    'AMS222',
                ),
            ],
        ),
        (
            'The technology: from copper to packets',
            "From heavy copper transformers to IEEE 1588 Precision Time Protocol network packets. Ward-Beck took fifty years of analog console discipline and translated it into Gigabit IP.",
            [
                (
                    'Products/OPENGEAR/D6201B/2015 - D6201B - Information Sheet (openGear Series).jpg',
                    'D6201B AES/EBU DA with SRC',
                ),
                ('Products/OPENGEAR/D6207A/2015 - D6207A - file.jpg', 'D6207A Dolby E / AC-3 decoder'),
                ('Products/RTO/RTO-144/19xx - RTO-144 - REV 10.pdf', 'RTO-144, rev 10'),
            ],
        ),
        (
            'Ten years early',
            "Ten years early. When the big console conglomerates finally started talking about IP audio in the 2020s, Ward-Beck had already deployed preMO across networks worldwide. That's true innovation.",
            [
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'preMO-A1, 2017',
                ),
                (
                    'Products/RAVENNA AES67/preMO-222/19xx - preMO-222 - Information Sheet.jpg',
                    'preMO-222, 2021',
                ),
            ],
        ),
        (
            'Legacy: built like tanks',
            "Even in the packet age, one thing never changed: build quality. Milled aluminum, industrial components, and obsessive craftsmanship that will still be transmitting packets thirty years from now.",
            [
                (
                    'Products/RAVENNA AES67/preMO-222/19xx - preMO-222 - Information Sheet.jpg',
                    'preMO-222, 2021',
                ),
                (
                    'Products/RAVENNA AES67/AMS222/19xx - AMS222 - Information Sheet.jpg',
                    'AMS222, 2021',
                ),
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'preMO-A1',
                ),
            ],
        ),
        (
            'End card',
            "Ward-Beck preMO: the future of broadcast audio, delivered a decade ahead of its time.",
            [],
        ),
    ],
}

PULLS = {
    'The first network': [
        'Products/RAVENNA AES67/32ME-N',
        'Products/RAVENNA AES67/AMS8-1AN',
        'Products/RAVENNA AES67/MLC8-N',
    ],
    'From turret': [
        'Consoles/1990-1999/940449 - WBZ Boston Radio Control Turrets Project No',
    ],
    'The technology': [
        'Products/OPENGEAR/D6201B',
        'Products/OPENGEAR/D6207A',
        'Products/RTO/RTO-144',
    ],
}

FILL = ['Products/RAVENNA AES67']

CIRCUITS = []
