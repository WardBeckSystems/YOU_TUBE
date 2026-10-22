"""Episode 6: Ten Years Early: preMO and the Network. Everything this episode is made of: its script and timeline (EPISODE), the archive folders
its beats pull more pictures from (PULLS, FILL), and its "Inside the …" circuit beats (CIRCUITS). build_series.py reads it."""

EPISODE = {
    'num': 6,
    'title': 'Ten Years Early: preMO and the Network',
    'span': (2013, 2021),
    'runtime': '10 min',
    'logline': ('Mic in, multicast out. From the first RAVENNA and AES67 meters to the preMO-A1 network '
     'microphone preamp at NAB 2017 and the preMO-221 and 222 in 2021: Ward-Beck put the microphone on '
     'the network a decade before the industry caught up.'),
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
            'DOCUMENTS/WBS.NAB - 2017 - Rack layout images/Merchandise 1 - PREmo/19xx - DOC - IMG_9780.jpg',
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
            ('A plywood rack on a workbench in Toronto, being laid out for NAB in 2017. At the top, an AMS2 '
             'monitor. At the bottom, a ten-port Cisco switch that powers the gear down the same cables that '
             'carry its audio. And beside it, a black box about the size of a paperback, with one knob, a '
             'small screen and one network jack: the preMO-A1. Its information sheet sums it up in four words. '
             '«Microphone in, multicast out.»'),
            [
                (
                    'DOCUMENTS/WBS.NAB - 2017 - Rack layout images/Merchandise 1 - PREmo/19xx - DOC - IMG_9780.jpg',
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
            ('For fifty years, audio in a broadcast plant travelled on copper: one balanced pair per signal, '
             "through jackfields, transformers and distribution amplifiers. Every one of those was Ward-Beck's "
             'business. In 2013 the Audio Engineering Society published AES67, a common way to send audio as '
             'packets over ordinary Ethernet, drawing on systems like RAVENNA that were already running. One '
             'cable can carry hundreds of channels, and any device on the network can listen to any other. The '
             'CBC Montreal intercom in 1971 was a matrix of wires. This is the same problem, solved with a '
             'switch.'),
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
            ("Ward-Beck's first answer was to do on the network what it had always done on copper: convert, "
             'meter and listen. The 32ME-N, from 2014, takes 16 AES signals onto an AES67 network and brings '
             '16 back, with a meter on every one of the 32 channels. The sheet calls it «a bi-directional '
             'AES67 converter on steroids». The AMS8-1AN, the same year, pulls eight signals off the network '
             'to a row of LED meters and a built-in speaker, so you can see and hear them. The AMS2-N, in '
             '2016, is a one-rack-unit monitor speaker that listens to RAVENNA streams as easily as an AES '
             'input. Its headline reads «This monitor rocks! Hear your networked audio». The MLC8-N mixes '
             'eight analog or AES sources, sets their levels, and delivers the mix to the network.'),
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
            ('Then they went to the start of the chain. «The dream of networked microphones made reality», '
             'says the preMO-A1 sheet. «Combining 50 years of pre-amplifier and format conversion experience, '
             'the preMO-A1 is the convergence of analog audio, digital conversion, and IP based networking.» '
             "It's a microphone preamp, an analog-to-digital converter, an AES67 stream builder and a network "
             'interface in one aluminium box, designed, the sheet says, with input from trailblazers of '
             'broadcast system engineering. You plug a microphone into the XLR, and an Ethernet cable into the '
             'back. That one cable carries the audio out and the power in. No snake, no stage box, no copper '
             'pair back to the control room.'),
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
            ('The input is a combo jack that takes a microphone or a line, from minus 60 to plus 10 dBm, with '
             '48-volt phantom power for condenser mics. The preamplifier is CMOS controlled, with up to 63 dB '
             'of gain set from the knob or remotely. It converts at 48 or 96 kilohertz, 24 bits, and the sheet '
             'claims more than 110 dB of dynamic range, credited to an analog-to-digital channel summation '
             'technique. The stream leaves through a standard RJ45 jack with low latency. A web page handles '
             'everything the old consoles did with jumpers and drawings: status, synchronization, the media '
             "clock, the network transport, the session description and who's connected to what. It runs from "
             'Power over Ethernet or a small adapter, and the case is built for the twenty-four-seven life of '
             'a broadcast plant. Later firmware added NMOS discovery and SMPTE ST 2110-30, so the rest of the '
             'plant could find it on its own.'),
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
            ('A microphone puts out a tiny signal, around a thousandth of a volt. For fifty years that signal '
             'travelled down a long copper pair, through a snake or a wall box, to a preamp in a console, '
             'picking up hum and losing level along the way. Ward-Beck spent decades building transformers, '
             'balanced inputs and careful grounding to protect it. The preMO takes the opposite approach. It '
             'raises the level and converts it to digital within a metre of the microphone, and from there the '
             "audio travels as numbers, which don't pick up hum and don't lose level over distance. The "
             'microphone is one more device on the network, with an address, a clock and a name.'),
            [
                (
                    'Products/RAVENNA AES67/preMO-A1/19xx - preMO-A1 - Issue 1 Three Quarter View.jpg',
                    'preMO-A1: XLR in, AES67 out',
                ),
            ],
        ),
        (
            'preMO-221 and preMO-222',
            ('In 2021 the preMO became a pair. The preMO-221 and 222 each put two microphone preamps on the '
             'network, each with its own mute, through XLR or quarter-inch inputs. The 221 adds a stereo '
             'headset amplifier and a balanced stereo line output on pluggable terminal blocks. The 222 drives '
             'two headsets, one jack on the front and one on the back, each with its own volume control. Both '
             "are AES67 and AES70 compliant, and both speak SMPTE 2110. There's a GPIO option on two RJ45 "
             'jacks, with illuminated capacitive touch switches, red and green or red and blue, so a talent '
             'can key a mic without a click or a pop. Microphone, headset and talkback in one box on one '
             "cable. It's the commentary position, rebuilt for the network."),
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
            ('Look at the GPIO option again and you can see the whole history of the company in it. In 1971 '
             'the CBC job was intercom: who can talk to whom. In the eighties and nineties it was turrets, '
             'small panels of keys for announcers to talk back, cough and switch their mics on. On the preMO '
             'the same keys come back as two lit touch switches on a network cable. The talent presses one, '
             'the preMO sends that press across the network, and the plant decides what it means. The '
             'intercom, the turret and the mic preamp, which used to be three products in three racks, are one '
             'small box.'),
            [
                (
                    'Products/RAVENNA AES67/preMO-221/19xx - preMO-221 - +GPIO option for PreMo-221 and PreMo-222.jpg',
                    '+GPIO switches, red/green or red/blue',
                ),
            ],
        ),
        (
            'AMS222: the monitor joins them',
            ('The AMS222 is the same idea in a rack: two networked microphone preamplifiers, a headset output '
             'and a stereo line output, with a speaker system of two full-range drivers and two woofers in one '
             "rack unit. Its sheet, like the preMO's, carries the logos of the groups writing the new "
             'standards: RAVENNA, AES67, AES70, SMPTE 2110, the Media Networking Alliance and AIMS, the '
             'Alliance for IP Media Solutions, where Ward-Beck was a member. Every sheet carries the same '
             'line: «The future of audio is by design.»'),
            [
                (
                    'Products/RAVENNA AES67/AMS222/19xx - AMS222 - Information Sheet.jpg',
                    'AMS222',
                ),
            ],
        ),
        (
            'The technology: from copper to packets',
            ('Look at what the cards do now. The openGear D6201B is a dual 1×4 AES/EBU distribution amplifier '
             'with sample-rate conversion. The D6203A and D6204A convert between analog and AES. The D6207A '
             'decodes Dolby E and AC-3. The -N products put audio on the network using RAVENNA and AES67, '
             'while the 32ME packs 32 channels of metering into one rack unit. The RTO-144 sheets record how '
             'every module connects. The jobs have stayed the same: distribute the signal, measure it, route '
             'it. The wiring changed from transformers and copper pairs to packets.'),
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
            ("Put the dates side by side. AES67 in 2013. Ward-Beck's first network converter and meter in "
             '2014. A network microphone preamp, powered by the cable that carries its audio, on the NAB floor '
             'in 2017, the same year SMPTE published ST 2110. In 2017 most broadcast plants still ran on '
             'copper, and an audio network was something you heard about at a conference. Over the next ten '
             'years that changed. New facilities were built around the network, and remote production became '
             'normal: a microphone at the venue, the audio on the network, and the mix done hundreds of '
             "kilometres away. That's what a preMO did, ten years earlier. It's the same pattern as 1971: a "
             "client with a problem nobody's catalogue could solve, and a small Toronto company that built the "
             'answer first.'),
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
            ('The last products in the archive are dated 2021: the AMS222 monitor and the preMO-221 and 222 '
             'preamps, all of them on the network. In January 2021, after more than fifty years, Ward-Beck '
             "announced that it would cease manufacturing. The gear didn't stop. Engineers had always said "
             'Ward-Beck was built like tanks, and the consoles and modules are still sought after by engineers '
             "and collectors. They've been modelled in software and kept running by the people who own them. A "
             'preservation society has gathered the schematics, the manuals and the history, which is how this '
             'series exists.'),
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
            ('This series is built from the Ward-Beck Systems archive. Drawings, manuals, ads and photos: '
             'WBSps.ca. If you have a Ward-Beck console, module or document, get in touch so it can go in the '
             'archive.'),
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
