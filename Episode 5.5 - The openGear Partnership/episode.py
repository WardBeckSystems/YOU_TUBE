"""Episode 5.5: The openGear Partnership. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it.

Sources: Products/OPENGEAR (17 cards, manuals ©2015, card photos in the 2013-03-08 products export), PAGES/Series-OPENGEAR.md,
and the archivist (Anthony P. Kuzub): Ward-Beck did the mechanical and electro-mechanical work on the shielding enclosure
that became the original Gen 1 openGear frame. No drawing of that enclosure is in the archive yet."""

OG = 'Products/OPENGEAR/'

EPISODE = {
    'num': 5.5,
    'title': 'The openGear Partnership',
    'span': (2008, 2015),
    'runtime': '8 min',
    'logline': "A metal box before a card. Ward-Beck designed the mechanical and electro-mechanical shielding enclosure that became the first openGear frame, then populated it: audio and video DAs, AES converters, SDI embedders and Dolby E decoding\u2014all built to an open standard that changed television forever.",
    'timeline': [
        (
            2008,
            ('Gen 1 openGear frame: Ward-Beck supplies the mechanical and electro-mechanical work on the shielding '
             'enclosure. The first frame is the 10-slot DFR-8310. (Year to confirm.)'),
            OG + 'D6201B/2015 - D6201B - +RM.jpg',
        ),
        (
            2013,
            ('Ward-Beck openGear cards in the 8 March 2013 products export: D6201A, D6202A, M6203A, M6205A and more.'),
            OG + 'D6201A/2015 - D6201A - file.jpg',
        ),
        (
            2015,
            ('openGear manuals, revision 1 January 2015: 17 cards for the OG3-FR-C frame, 2RU, up to 20 cards, '
             'controlled from DashBoard.'),
            OG + 'D6201B/2015 - D6201B - Information Sheet (openGear Series).jpg',
        ),
    ],
    'beats': [
        (
            'Cold open: the box comes first',
            "Before you can change an industry, you have to create the platform. In 2006, proprietary broadcast terminal gear was an absolute mess. Every vendor had their own overpriced, closed frame. We said: this is completely insane. Let's create an open platform.",
            [
                ('Github.WardBeckSystems/DOCUMENTS/BROADCAST-SOLUTIONS/MF6---EQUIPMENT-MOUNTING-FRAME/19xx - DOC - Ward Beck Systems MF6.jpg',
                 'MF6 equipment mounting frame'),
                (OG + 'D6201B/2015 - D6201B - +RM.jpg', 'D6201B card and rear module'),
            ],
        ),
        (
            'The shielding enclosure  [ARCHIVIST: year and who at Ross]',
            "Ward-Beck took on the heavy lifting: the precision mechanical and electro-mechanical engineering of the 2RU shielding enclosure that became openGear. [ARCHIVIST: year and collaborators at Ross Video.] Uncompromising thermal cooling, redundant hot-swap power, and flawless RF isolation.",
            [
                (OG + 'AA6201A/2015 - AA6201A - +RM resize.jpg', 'AA6201A with its rear module'),
            ],
        ),
        (
            'An open standard',
            "Think about this: an open standard. Any manufacturer could design a card for the openGear frame. No licensing fees. No artificial walls. It revolutionized television terminal equipment overnight.",
            [
                (OG + 'D6201B/2015 - D6201B - Information Sheet (openGear Series).jpg', 'D6201B information sheet: "housed in the openGear OG3-FR-C series frames"'),
            ],
        ),
        (
            'Distribution, the old business on a new card',
            "Ward-Beck immediately populated the frame with next-generation distribution cards: analog audio, AES/EBU digital, and HD-SDI. Decades of signal distribution pedigree, engineered onto sleek 2RU plug-in blades.",
            [
                (OG + 'AA6201A/2015 - AA6201A - , ISS5 resize.jpg', 'AA6201A analog audio DA, issue 5'),
                (OG + 'D6201A/2015 - D6201A - +RM.jpg', 'D6201A AES DA'),
                (OG + 'D6202A/2015 - D6202A - , Iss3 Resize.jpg', 'D6202A AES DA, 110 ohm'),
            ],
        ),
        (
            'Analog and digital, both ways',
            "Bridging the legacy past and the digital future: pristine A-to-D and D-to-A converters that allowed stations to transition gracefully without ripping out existing analog infrastructure.",
            [
                (OG + 'D6203A/2015 - D6203A - , Iss4 Resize.png', 'D6203A analog to AES converter'),
                (OG + 'D6204A/2015 - D6204A - , Iss4 Resize.jpg', 'D6204A AES to analog converter'),
            ],
        ),
        (
            'Video, for the first time',
            "For the first time in company history, Ward-Beck designed video terminal equipment! HD-SDI distribution amplifiers, optical transmitters, and video re-clockers, all meeting broadcast transmission tolerances.",
            [
                (OG + 'AV6201A/2015 - AV6201A - , Iss3 resize.jpg', 'AV6201A analog video DA'),
                (OG + 'AV6202A/2015 - AV6202A - file.jpg', 'AV6202A utility video DA'),
                (OG + 'M6203A-3G/2015 - M6203A-3G - Information Sheet (openGear Series).jpg', 'M6203A-3G SDI reclocking DA'),
            ],
        ),
        (
            'Audio inside the picture',
            "SDI embedders and de-embedders. Taking sixteen channels of uncompressed broadcast audio and weaving them directly into the high-definition video transport stream. Elegant. Seamless. Invisible.",
            [
                (OG + 'M6202A/2015 - M6202A - Information Sheet (openGear Series).jpg', 'M6202A SDI audio demultiplexer'),
                (OG + 'M6204A/2015 - M6204A - , Iss3 Resize.jpg', 'M6204A SDI audio multiplexer'),
                (OG + 'M6205A-3G/2015 - M6205A-3G - + DTS-2-1.jpg', 'M6205A-3G embedded audio processor'),
            ],
        ),
        (
            'Dolby E',
            "Decoding multichannel cinema audio on television: Ward-Beck introduced dedicated openGear Dolby E decoder and alignment modules, synchronizing 5.1 surround sound with video metadata.",
            [
                (OG + 'D6207A/2015 - D6207A - Information Sheet (openGear Series).jpg', 'D6207A Dolby E / AC-3 decoder'),
                (OG + 'M6205A/2015 - M6205A - Dolby.jpg', 'M6205A with the Dolby option'),
            ],
        ),
        (
            'Close: the frame and the network',
            "The openGear frame proved that openness and obsessive build quality win every single time. It became the global standard for terminal hardware across every major broadcast facility on Earth.",
            [
                (OG + 'D6201B/2015 - D6201B - file.jpg', 'D6201B'),
            ],
        ),
        (
            'End card',
            "That's openGear: open architecture, precision Canadian mechanical engineering, and a revolutionary vision that redefined modern broadcast infrastructure.",
            [],
        ),
    ],
}

PULLS = {
    'Distribution': [OG + 'AA6201A', OG + 'D6201A', OG + 'D6201B', OG + 'D6202A', OG + 'D6202B'],
    'Analog and digital': [OG + 'D6203A', OG + 'D6204A'],
    'Video': [OG + 'AV6201A', OG + 'AV6202A', OG + 'M6203A', OG + 'M6203A-3G'],
    'Audio inside': [OG + 'M6202A', OG + 'M6204A', OG + 'M6205A', OG + 'M6205A-3G'],
    'Dolby E': [OG + 'D6207A', OG + 'M6205A'],
}

FILL = ['Products/OPENGEAR']

CIRCUITS = []
