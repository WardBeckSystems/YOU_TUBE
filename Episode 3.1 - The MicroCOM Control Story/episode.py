"""Episode 3.1: The MicroCOM Control Story. How the MicroCOM II was programmed: the assignment computer, the program
(MCOM.EXE v3.20), the files it kept, the serial link to the frame, what went down it and how often, and what sat in the
frame at the other end. build_series.py reads it.

Sources: the 1988 MicroCOM II manual (Products/MICRO SERIES/microCOM II, issue #2, pages 1-1, 2-1, 2-4, 3-1 to 3-7), and
the reverse engineering of MCOM.EXE v3.20 (WBSps.env/wbsPS-NOT UPLOADED/Microcom software: docs/ and mcom-web/specs/).
The screens are the original program running unmodified in the mcom-tui emulator, against a simulated frame; the
diagrams are drawn from those two sources. [ARCHIVIST] marks what to confirm."""

MC2 = 'Products/MICRO SERIES/microCOM II/'
SW = MC2 + '1993 - microCOM II - Assignment Software v3.20 - '
SCREEN = lambda n: SW + f'screen {n} (emulated).png'
DIAGRAM = lambda n: SW + f'diagram {n} (drawn).png'

EPISODE = {
    'num': 3.1,
    'title': 'The MicroCOM Control Story',
    'span': (1988, 1993),
    'runtime': '10 min',
    'logline': ('How the MicroCOM II was told what to do: a DOS program on an IBM-type PC, four small files, a '
                'twelve-hundred-baud cable, thirty-five-byte blocks, and a frame full of microcontrollers that '
                'never needed the computer once the show was on.'),
    'timeline': [
        (
            1988,
            'MicroCOM II manual, issue #2, 17 March 1988: an IBM-PC type "Central Assignment Computer" programs the matrix.',
            MC2 + '1988 - microCOM II - 002.jpg',
        ),
        (
            1991,
            'MicroCOM II Assignment Software: copyright 1991, developed for Ward-Beck by Weitech Computer Solutions.',
            SCREEN('12 - About box'),
        ),
        (
            1993,
            'Version 3.20, Release 3.2: copyright 1991, 92, 93. Microsoft C and the TCXL text-window library, 198,167 bytes.',
            SCREEN('02 - Title and status panel'),
        ),
        (
            2026,
            'MCOM.EXE decompiled (532 functions) and running again, unmodified, in an 8086 emulator with a simulated frame.',
            SCREEN('09 - Upload in progress'),
        ),
    ],
    'beats': [
        (
            'Cold open: Release 3.2',
            ('Grey screen, red letters, a blue status panel. MicroCOM, Communications System, Release 3.2. This is the '
             'program that told a Ward-Beck intercom matrix who could talk to whom. It is one hundred and ninety-eight '
             'thousand bytes long, it ran on a DOS computer, and it never carried a single word of audio. This is the '
             'story of how it worked.'),
            [
                (SCREEN('02 - Title and status panel'), 'MicroCOM II Assignment Software, Release 3.2 · 1993|26'),
            ],
        ),
        (
            'The computer in the corner',
            ('The manual of 1988 calls it the Central Assignment Computer: an IBM-PC type personal computer, on a desk '
             'beside the racks. From it, an operator could reprogram every communications terminal from one point. '
             'And the manual is clear about its place. The computer only has to be on line when you make changes. '
             'Once the plan is in the frame, the computer can be switched off, and the intercom carries on.'),
            [
                (MC2 + '1988 - microCOM II - 004 - Picture.jpg', 'WBS MicroCOM II racks, with the assignment computer'),
                (MC2 + '1988 - microCOM II - 002.jpg', 'The 1988 menu: create or edit a file, then transfer it to the system'),
            ],
        ),
        (
            'What was in the frame',
            ('At the other end of the cable was the frame. Its audio switches are blocks of twenty-four inputs by twenty-four '
             'outputs, built from M724B modules: twenty-four solid-state switches on each output bus. M771 latches hold '
             'which switches are closed. Above them sit M8506 matrix controllers, sixteen-bit microcontrollers running at '
             'sixteen megahertz, joined by an internal sixteen-bit bus. M8502 and M8504 cards each look after twenty-four '
             'panels. One more card, the M8504-1, is the PC controller: the only part of the frame that ever hears from '
             'the computer. What has been set up is kept in electrically erasable memory, so after a power cut the system '
             'restarts in seconds, with no batteries and no computer.'),
            [
                (DIAGRAM('01 - The control chain'), 'From the PC to the crosspoint'),
                (MC2 + '1988 - microCOM II - 018.jpg', 'Basic MicroCOM II control system, manual pp. 3-6, 3-7 · 1988|21'),
                (MC2 + '1988 - microCOM II - 016.jpg', 'Central matrix: communications audio interconnect · 1988|21'),
            ],
        ),
        (
            'The panels keep talking',
            ('Every M7880 panel needs only three pairs of wires: audio in, audio out, and data. The data pair is a balanced '
             'RS-422 line that can run two kilometres. Over it, the frame and the panels exchange crosspoint data about '
             'twenty times a second, all day long. Each panel has ten keys with four-character displays, and a keypad '
             'with eighteen prefix codes, primary in red and secondary in blue. A new panel plugged in simply learns the '
             'current setup from the frame.'),
            [
                (MC2 + '1988 - microCOM II - 011.jpg', 'M7880 communications terminal, manual p. 2-2'),
                (MC2 + '1988 - microCOM II - 006.jpg', 'Introduction: three pairs per terminal, refreshed twenty times a second'),
            ],
        ),
        (
            'The program',
            ('The software was written for Ward-Beck by Weitech Computer Solutions, in Microsoft C, with a window library '
             'called TCXL. A menu bar across the top: Define System, Data Transfer, Terminal Assignments, Utilities, Quit. '
             'A blue status panel at the bottom: the setup, the size, which terminal file and which overlay are active, '
             'and whether the matrix is on line. Below it, one red line. That red line is the program\'s only dialog box. '
             'Every prompt and every error appears there.'),
            [
                (SCREEN('03 - Define System menu'), 'Define System: eight editors'),
                (SCREEN('01 - New Configuration'), 'First run: a directory, a setup name, a size and a matrix ID'),
            ],
        ),
        (
            'Naming the plant',
            ('Everything starts in the Matrix Index Table. One line per bus: a four-letter name, the talk and listen '
             'attributes, a description, and the model of panel plugged in. The names do real work. A bus called IF01 '
             'becomes interrupted foldback number one. A bus called CAM1 becomes a camera. The description, Director, '
             'Technical Director, is for people only. It is never sent to the frame.'),
            [
                (SCREEN('04 - Matrix Index Table'), 'The Matrix Index Table, with a small demonstration plant'),
                (SCREEN('05 - Terminal type pick list'), 'F2: which panel is plugged into this bus'),
            ],
        ),
        (
            'Programming a panel',
            ('Then the panels. The editor draws the real key layout of each model: keys one to six, A to D. Type a name '
             'under a key, and the key now reaches that bus. Underneath, the key does not store a name at all. It stores '
             'a bus number and an attribute: talk, listen, or both. Group, call and camera keys use the same two bytes '
             'with a special attribute. Rename a bus and every key that points at it follows.'),
            [
                (SCREEN('06 - M7880 key assignment'), 'The director\'s M7880: ten keys, programmed'),
            ],
        ),
        (
            'The plan on disk',
            ('All of this lived in four small binary files. The matrix index, the overlay, the terminal keys, and the '
             'pegboard. For a forty-eight bus system they add up to under eight thousand bytes. F10 writes an editor\'s '
             'part of a file in place. Escape throws the edits away and reads the file again. The disk, not the screen, '
             'is the truth. That matters, because every upload reads its data from the files, so the frame always holds '
             'exactly what was saved.'),
            [
                (DIAGRAM('05 - The four files'), 'The plan on disk: four small files'),
            ],
        ),
        (
            'The cable to the frame',
            ('The link was the PC\'s first serial port, COM1, at twelve hundred baud, eight bits, no parity. The program '
             'did not drive the serial chip itself. It asked the computer\'s BIOS to send each byte. And the frame sets '
             'the pace. While it is idle, it keeps sending one character, ENQ: I am here, ready. When the PC has '
             'something, it answers ACK. The frame replies SYN: go ahead. The PC sends one block, and the frame answers '
             'ACK, accepted, or a carriage return, rejected. Four tries, then the upload is marked invalid.'),
            [
                (DIAGRAM('02 - One block one handshake'), 'One block, one handshake'),
                (SCREEN('08 - Upload window'), 'Data Transfer: press Enter to upload'),
            ],
        ),
        (
            'Inside one block',
            ('Every block is thirty-five bytes. A start byte. A type: this one means index data. A block number, and the '
             'same number turned upside down, as a check. Then thirty bytes of data, and a checksum. In an index block '
             'the thirty bytes are six buses: four letters of name and one byte of attributes each. Here is the first '
             'block of a real upload: DIR, TD, AUD, FM, CAM1, CAM2. A whole forty-eight bus index and keypad is eleven '
             'blocks, about three seconds on the wire.'),
            [
                (DIAGRAM('03 - Inside one block'), 'The first block of an Index and Keypad upload, byte by byte'),
                (SCREEN('09 - Upload in progress'), 'Waiting for sync: the bar moves one block at a time'),
            ],
        ),
        (
            'How often did they talk?',
            ('So how often did the computer and the frame connect? Hardly ever. The program listens once when it starts, '
             'for two seconds, to show ON-LINE or OFF-LINE. After that it touches the port only when someone chooses an '
             'upload, presses F9 on a panel, or runs the Data Link Test. It never asks the frame a question, and this version never '
             'reads a setup back. The busy conversation was inside the frame: panels and controllers, twenty times a '
             'second. The manual calls the transfers subliminal. They slipped in without disturbing the intercom in use.'),
            [
                (DIAGRAM('04 - How often they talked'), 'Three clocks: panels, frame, computer'),
                (SCREEN('11 - Data Link Test'), 'Data Link Test: twelve hundred baud, N, 8, 1'),
                (SCREEN('10 - Upload complete'), 'Data Upload Complete'),
            ],
        ),
        (
            'Why it was built this way',
            ('Every choice follows from one idea. The computer is the editor, not the controller. The frame runs the show, '
             'so it decides when it can take a block. The plan is kept on disk and in print, so uploads come from the '
             'saved files. The link is slow and simple, so any PC and any cable will do. And because nothing on air '
             'depends on the computer, a crashed PC in nineteen ninety-three meant nothing worse than a late change.'),
            [
                (SCREEN('07 - Data Transfer menu'), 'Data Transfer: one upload per part of the plan'),
                (MC2 + '1988 - microCOM II - 017.jpg', 'Central matrix control, manual pp. 3-4, 3-5 · 1988|21'),
            ],
        ),
        (
            'Running it again  [ARCHIVIST: which sites ran v3.20]',
            ('The program survives in the archive. In twenty twenty-six it was taken apart, all five hundred and thirty-two '
             'functions, and every file format and every byte on the wire was written down. The original program runs '
             'again, unchanged, on an emulated PC, and it uploads to a simulated frame that answers ENQ, SYN and ACK '
             'just as the hardware did. Version three point two zero, developed for Ward-Beck Systems by Weitech.'),
            [
                (SCREEN('12 - About box'), 'MicroCOM II Assignment Software, Version 3.20'),
                (SW + 'help screens (rendered).png', 'The help file, MCOM.HLP'),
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
    'What was in the frame': [(MC2.rstrip('/'), r'1988 - microCOM II - 01[5-8]')],
    'The panels': [(MC2.rstrip('/'), r'1988 - microCOM II - 01[0-4]')],
}

FILL = [(MC2.rstrip('/'), r'Assignment Software v3\.20 - (screen|diagram)')]

CIRCUITS = []
