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
    'logline': "How the MicroCOM II was told what to do: a DOS program on an IBM-type PC, four small files, a twelve-hundred-baud cable, thirty-five-byte blocks, and a frame full of microcontrollers that never needed the computer once the show was on, darling.",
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
            "Slip into 1988 with me, darling... where a 5.25-inch floppy disk holds the secret to an entire television plant. This is Release 3.2 of the MicroCOM II control software\u2014pure, intoxicating DOS efficiency.",
            [
                (SCREEN('02 - Title and status panel'), 'MicroCOM II Assignment Software, Release 3.2 · 1993|26'),
            ],
        ),
        (
            'The computer in the corner',
            "In the corner of master control sat an IBM-compatible PC with an amber or green monitor. It wasn't there to process audio\u2014it was there to whisper commands to the matrix.",
            [
                (MC2 + '1988 - microCOM II - 004 - Picture.jpg', 'WBS MicroCOM II racks, with the assignment computer'),
                (MC2 + '1988 - microCOM II - 002.jpg', 'The 1988 menu: create or edit a file, then transfer it to the system'),
            ],
        ),
        (
            'What was in the frame',
            "Across the room stood the MicroCOM II frame, packed with microcontrollers and analog crosspoints. Once the PC uploaded the plan, honey, the frame took over and ran the entire show completely on its own.",
            [
                (DIAGRAM('01 - The control chain'), 'From the PC to the crosspoint'),
                (MC2 + '1988 - microCOM II - 018.jpg', 'Basic MicroCOM II control system, manual pp. 3-6, 3-7 · 1988|21'),
                (MC2 + '1988 - microCOM II - 016.jpg', 'Central matrix: communications audio interconnect · 1988|21'),
            ],
        ),
        (
            'The panels keep talking',
            "Even if you yanked the computer's plug right in the middle of a live broadcast, the intercom panels never skipped a beat. Talk about confidence and stamina!",
            [
                (MC2 + '1988 - microCOM II - 011.jpg', 'M7880 communications terminal, manual p. 2-2'),
                (MC2 + '1988 - microCOM II - 006.jpg', 'Introduction: three pairs per terminal, refreshed twenty times a second'),
            ],
        ),
        (
            'The program',
            "Boot up DOS, launch the program, and watch the ASCII menus dance. You could map crosspoints, assign priorities, and configure panel buttons with a few satisfying keystrokes.",
            [
                (SCREEN('03 - Define System menu'), 'Define System: eight editors'),
                (SCREEN('01 - New Configuration'), 'First run: a directory, a setup name, a size and a matrix ID'),
            ],
        ),
        (
            'Naming the plant',
            "Give every studio and station a sexy four-character name: 'DIR1', 'CAM2', 'TAPE', 'HOST'. In the world of 80s broadcasting, darling, knowing who's on the other end is half the thrill.",
            [
                (SCREEN('04 - Matrix Index Table'), 'The Matrix Index Table, with a small demonstration plant'),
                (SCREEN('05 - Terminal type pick list'), 'F2: which panel is plugged into this bus'),
            ],
        ),
        (
            'Programming a panel',
            "Assigning keys was pure pleasure. Press a button on your turret, and instantly you're connected to the audio booth, video control, or talent earpiece.",
            [
                (SCREEN('06 - M7880 key assignment'), 'The director\'s M7880: ten keys, programmed'),
            ],
        ),
        (
            'The plan on disk',
            "Everything saved to four neat little binary files on disk. Pop the floppy in your pocket, walk into another broadcast truck, and boom\u2014your dream setup is loaded in seconds.",
            [
                (DIAGRAM('05 - The four files'), 'The plan on disk: four small files'),
            ],
        ),
        (
            'The cable to the frame',
            "A single RS-232 serial cable ran from the PC's COM port to the frame, purring along at 1200 baud. Slow, steady, and completely reliable.",
            [
                (DIAGRAM('02 - One block one handshake'), 'One block, one handshake'),
                (SCREEN('08 - Upload window'), 'Data Transfer: press Enter to upload'),
            ],
        ),
        (
            'Inside one block',
            "Data traveled in tight thirty-five-byte blocks. Each packet carried button mappings, LED tally states, and crosspoint addresses, verified by a checksum that kept errors completely locked out.",
            [
                (DIAGRAM('03 - Inside one block'), 'The first block of an Index and Keypad upload, byte by byte'),
                (SCREEN('09 - Upload in progress'), 'Waiting for sync: the bar moves one block at a time'),
            ],
        ),
        (
            'How often did they talk?',
            "The PC and frame chatted only when changes occurred. Once the show went live, the serial line fell silent while the matrix performed flawlessly in the dark.",
            [
                (DIAGRAM('04 - How often they talked'), 'Three clocks: panels, frame, computer'),
                (SCREEN('11 - Data Link Test'), 'Data Link Test: twelve hundred baud, N, 8, 1'),
                (SCREEN('10 - Upload complete'), 'Data Upload Complete'),
            ],
        ),
        (
            'Why it was built this way',
            "Ward-Beck understood that live TV is unforgiving. Relying on an operating system for live audio switching was unthinkable; distributed hardware microcontrollers guaranteed the show would never go dark.",
            [
                (SCREEN('07 - Data Transfer menu'), 'Data Transfer: one upload per part of the plan'),
                (MC2 + '1988 - microCOM II - 017.jpg', 'Central matrix control, manual pp. 3-4, 3-5 · 1988|21'),
            ],
        ),
        (
            'Running it again  [ARCHIVIST: which sites ran v3.20]',
            "Decades later, booting up that DOS disk in an emulator feels like pure nostalgia. The green cursor blinks, ready to program the panels all over again.",
            [
                (SCREEN('12 - About box'), 'MicroCOM II Assignment Software, Version 3.20'),
                (SW + 'help screens (rendered).png', 'The help file, MCOM.HLP'),
            ],
        ),
        (
            'End card',
            "That was MicroCOM II: 1200 baud of digital seduction, commanding hundreds of crosspoints behind the biggest broadcasts of the 80s and 90s.",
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
