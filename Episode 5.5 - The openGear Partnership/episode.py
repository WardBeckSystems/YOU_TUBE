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
    'logline': ('A metal box before a card. Ward-Beck did the mechanical and electro-mechanical work on the shielding '
                'enclosure that became the first openGear frame, then filled it: audio and video DAs, AES converters, '
                'SDI embedders and a Dolby E decoder, all built to an open standard.'),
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
            ('Before you can sell a card, someone has to build the thing it slides into. A broadcast frame looks simple: '
             'a steel box, a backplane, a fan and a power supply. Getting it right is harder. It has to keep '
             'interference out, keep the heat moving and line every card up with its connector, thousands of times. '
             'Ward-Beck had been building frames like that since the MF6 in the sixties.'),
            [
                ('DOCUMENTS/BROADCAST-SOLUTIONS/MF6---EQUIPMENT-MOUNTING-FRAME/19xx - DOC - Ward Beck Systems MF6.jpg',
                 'MF6 equipment mounting frame'),
                (OG + 'D6201B/2015 - D6201B - +RM.jpg', 'D6201B card and rear module'),
            ],
        ),
        (
            'The shielding enclosure  [ARCHIVIST: year and who at Ross]',
            ('When Ross Video set out to build an open frame, Ward-Beck did the mechanical and electro-mechanical work '
             'on its shielding enclosure: the metalwork that keeps the noise of a full rack out of the signals inside. '
             'That enclosure became the original, first-generation openGear frame. The early manuals still remember it. '
             'The first rear modules, they say, were designed for use exclusively with the ten-slot DFR-8310 frame.'),
            [
                (OG + 'AA6201A/2015 - AA6201A - +RM resize.jpg', 'AA6201A with its rear module'),
            ],
        ),
        (
            'An open standard',
            ('openGear was the opposite of a closed catalogue. Ross published the frame, and any manufacturer could '
             'build cards for it. Every Ward-Beck manual says the same thing: a component product of the openGear 8000 '
             'series frame. The later OG3-FR-C frame is two rack units high and holds up to twenty cards. Each card is '
             'set up and monitored from DashBoard, over the frame\'s own control bus. A station could mix makers in '
             'one frame and run them all from one screen.'),
            [
                (OG + 'D6201B/2015 - D6201B - Information Sheet (openGear Series).jpg', 'D6201B information sheet: "housed in the openGear OG3-FR-C series frames"'),
            ],
        ),
        (
            'Distribution, the old business on a new card',
            ('So what did Ward-Beck put in the frame? First, what it had always made: distribution amplifiers. The '
             'AA6201A is an analog audio DA, mono one-in eight-out or stereo. The D6201A and D6201B distribute AES on 75 '
             'ohm coax, with sample-rate conversion, and the D6202 does the same on 110 ohm balanced pairs. The job is '
             'the one the 600 series did in 1968: take one signal and feed the whole plant.'),
            [
                (OG + 'AA6201A/2015 - AA6201A - , ISS5 resize.jpg', 'AA6201A analog audio DA, issue 5'),
                (OG + 'D6201A/2015 - D6201A - +RM.jpg', 'D6201A AES DA'),
                (OG + 'D6202A/2015 - D6202A - , Iss3 Resize.jpg', 'D6202A AES DA, 110 ohm'),
            ],
        ),
        (
            'Analog and digital, both ways',
            ('In between the old plant and the new one sit the converters. The D6203A takes analog audio to AES and '
             'distributes it. The D6204A brings AES back to analog. Two small boards, and a station could keep its '
             'copper and its consoles while the rest of the building went digital.'),
            [
                (OG + 'D6203A/2015 - D6203A - , Iss4 Resize.png', 'D6203A analog to AES converter'),
                (OG + 'D6204A/2015 - D6204A - , Iss4 Resize.jpg', 'D6204A AES to analog converter'),
            ],
        ),
        (
            'Video, for the first time',
            ('Then something new for an audio company: video. The AV6201A is an analog video DA with a differential '
             'input, clamping and cable equalization. The AV6202A is a utility video DA. And the M6203A, in its 3G '
             'version, reclocks one SDI input to eight outputs, from standard definition up to 3G.'),
            [
                (OG + 'AV6201A/2015 - AV6201A - , Iss3 resize.jpg', 'AV6201A analog video DA'),
                (OG + 'AV6202A/2015 - AV6202A - file.jpg', 'AV6202A utility video DA'),
                (OG + 'M6203A-3G/2015 - M6203A-3G - Information Sheet (openGear Series).jpg', 'M6203A-3G SDI reclocking DA'),
            ],
        ),
        (
            'Audio inside the picture',
            ('By then the audio often travelled inside the video signal: up to sixteen channels embedded in an SDI '
             'stream. The M6202A takes them out, three groups to six AES outputs. The M6204A puts eight AES signals '
             'back in. The M6205A sits in the middle and works on the audio without leaving the stream: level trim, '
             'channel swap and shuffle.'),
            [
                (OG + 'M6202A/2015 - M6202A - Information Sheet (openGear Series).jpg', 'M6202A SDI audio demultiplexer'),
                (OG + 'M6204A/2015 - M6204A - , Iss3 Resize.jpg', 'M6204A SDI audio multiplexer'),
                (OG + 'M6205A-3G/2015 - M6205A-3G - + DTS-2-1.jpg', 'M6205A-3G embedded audio processor'),
            ],
        ),
        (
            'Dolby E',
            ('Surround sound arrived in television packed into Dolby E and AC-3. The D6207A decodes both, with sample '
             'rate conversion, and its T6305A rear module pulls out the metadata that travels with them.'),
            [
                (OG + 'D6207A/2015 - D6207A - Information Sheet (openGear Series).jpg', 'D6207A Dolby E / AC-3 decoder'),
                (OG + 'M6205A/2015 - M6205A - Dolby.jpg', 'M6205A with the Dolby option'),
            ],
        ),
        (
            'Close: the frame and the network',
            ('Seventeen cards are in the archive, every manual dated 2015, every information sheet headed First by '
             'Design. They hold the old jobs of distributing, converting and measuring, built into a box Ward-Beck '
             'helped make. The next step took the signal out of the frame and onto the network.'),
            [
                (OG + 'D6201B/2015 - D6201B - file.jpg', 'D6201B'),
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
    'Distribution': [OG + 'AA6201A', OG + 'D6201A', OG + 'D6201B', OG + 'D6202A', OG + 'D6202B'],
    'Analog and digital': [OG + 'D6203A', OG + 'D6204A'],
    'Video': [OG + 'AV6201A', OG + 'AV6202A', OG + 'M6203A', OG + 'M6203A-3G'],
    'Audio inside': [OG + 'M6202A', OG + 'M6204A', OG + 'M6205A', OG + 'M6205A-3G'],
    'Dolby E': [OG + 'D6207A', OG + 'M6205A'],
}

FILL = ['Products/OPENGEAR']

CIRCUITS = []
