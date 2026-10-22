# Episode 7 draft: the WBSps, the Ward-Beck Systems Preservation Society, told as the story of its website,
# from a console moved out of CBC Regina in 2003 to the sorted archive of 2026, and of the people who kept going after the consoles.
# Same shapes as build_series.EPISODES / PULLS / FILL and circuits.json. All paths are relative to 2026/.
# Sources: the old site pages in WBSps.env/wbsps - website ARCHIVE (jan 2006 shell, ARCHIVE/old website/inside.htm news 2003-2006,
# CURRENT SITE/index.htm news 2009-2011, members pages, maintenance.htm, faq.htm), the letter from Eugene Johnson dated June 2, 2009
# (CURRENT SITE/Letter from Eugene at Ward-Beck Systems.jpg), the forum backup tandapho_WBSPS004-complete_2014-05-13.sql.gz (counts only),
# WBSps.ca Archive adding.docx, WARREN MARCH 20 2012/, PAGES/Console-lives.md, PAGES/People.md, THANKS.md, Home.md, STATUS.md,
# WBSps-Archive-Letter.html, DOCUMENTS/*, PHOTOS/Photos, and the docstrings of timelines/*.py.
# Episode 5 already tells WILMA and the consoles of Mark, Richard, Glenn Fricker and fluidaudio: this episode only points to them.

EPISODE = {
    "num": 7,
    "title": "The WBSps: Preservation Society",
    "span": (2003, 2026),
    "runtime": "10 min",
    "logline": "In 2003 a twenty-year-old in Saskatoon moved a Ward-Beck console out of CBC Regina and started a website to find its manuals. "
               "Twenty-three years later that site is WBSps.ca and WBSps.Kuzub.com: a sorted archive of almost 15,000 files. "
               "The story of the Ward-Beck Systems Preservation Society, and of what people did after the consoles.",
    "timeline": [
        (2003, "May: the console from CBC Regina Studio 2 is taken down and moved. August 20: first news on the WBSPS site. "
               "August 29: a box of manuals arrives from Ward-Beck in Toronto. Wayne Barron and Lenny Milne join.",
         "DOCUMENTS/APK/2006-01-03 - consol/19xx - DOC - _untitled_ 011.jpg"),
        (2004, "Lenny Milne's L2042, 'reBECKa', set up with his M460 strips. Ads from the archive posted to the site.",
         "DOCUMENTS/Done/Done - L2042 Console/19xx - DOC - L2042 - P06.jpg"),
        (2006, "May 31: first post on the WBSPS forum. November: price guide, more manuals scanned, a tour of the Ward-Beck factory.",
         "DOCUMENTS/old website/Rackmounting/19xx - DOC - wbskit2.jpg"),
        (2009, "June 2: Eugene Johnson, Managing Director, gives written permission to post Ward-Beck manuals and pictures. "
               "August 17: 48 more manuals uploaded.",
         "Modules/INPUT-PRE-AMPS/M470/1984 - 470-01-006 - M470E INPUT MODULE FUNCTIONAL DIAGRAM - DRN JP - ENG ELJ - ISS 1.jpg"),
        (2011, "The old domain expires by accident. August 3: the site is back online at WBSps.ca.", None),
        (2012, "WSVN Miami console drawings scanned, March 20 (folder 'WARREN MARCH 20 2012'). Project WILMA.", None),
        (2013, "April 8: Ward-Beck's job binders photographed on the shelf, spine by spine.",
         "DOCUMENTS/RAW Photos/WBS BINDER SPINE PICTURES/19xx - DOC - IMG_2048-2013-04-08.jpg"),
        (2014, "May: forum backup holds 467 members, 669 topics and 3,405 posts. June: drawings photographed under a desk lamp.",
         "PHOTOS/Photos/2014-06-27-18.40.52.jpg"),
        (2017, "May 22: old NAB show photos and ads photographed for the archive.",
         "ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_122029_015.jpg"),
        (2021, "Ward-Beck stops manufacturing. RTO rack chassis for vintage modules, 'supported by the WBSPS'. "
               "March: six days of scanning large drawings.",
         "DOCUMENTS/RAW Photos/2021 Information sheets/19xx - DOC - RTO Racks Information Sheet.jpg"),
        (2022, "February: 11 by 48 inch drawings scanned.",
         "DOCUMENTS/RECENT SCANS/WBSps.ca - 20220208 - 11 x 48s/19xx - DOC - 2022-2-8-21-22-46.jpg"),
        (2026, "Everything sorted into one archive: 14,908 files, 521 models, 310 jobs, 27,076 pages of text. "
               "October 18: Ward-Beck's engineering drive arrives. WBSps.ca and WBSps.Kuzub.com.",
         "PHOTOS/Drawings/1973 - 1-120-02-001 - EXTENDED RANGE VU SCHEMATIC - DRN GEB - ISS 7.jpg"),
    ],
    "beats": [
        ("Cold open: it rained on the way to Regina",
         "May 2003. A console is coming out of Studio 2 at the CBC in Regina. It was installed in September 1982 and cost "
         "137 thousand dollars. Twenty M470A preamps, nineteen M462B equalizers, eight M466 compressors, a 384-point patch bay. "
         "Every module is pulled and packed. The frame goes on Kevin's truck. The truck box is eight feet long, and the console is six foot eight. "
         "It rains on the way, so it rides in poly under a tarp. It fits in the elevator, just. "
         "The room it's going to is a hundred inches wide. It fits with twenty inches to spare.",
         [("DOCUMENTS/Members/Tony/2003 - DOC - Take down - May 9 - 2003 - CBC - Jeff and the guys.jpg", "Taking it down: Studio 2, CBC Regina, May 9, 2003|36"),
          ("DOCUMENTS/Members/Tony/2003 - DOC - Take down - May 9 - 2003 - CBC - Guys Looking at snakes.jpg", "Every module pulled and packed: the crew and the snakes, May 2003|36"),
          ("DOCUMENTS/Members/Tony/19xx - DOC - The move - May 14 - Moving - Kevin.jpg", "Kevin and his truck, the move, May 14, 2003|36"),
          ("DOCUMENTS/Members/Tony/19xx - DOC - The move - May 14 - Moving - Off the Truck.jpg", "Off the truck, still in its poly, May 14, 2003|36"),
          ("DOCUMENTS/Members/Tony/19xx - DOC - The move - May 14 - Moving - View of console through window.jpg", "In the room it was going to, with the inches to spare, 2003|36"),
          ("DOCUMENTS/APK/2006-01-03 - consol/19xx - DOC - _untitled_ 011.jpg", "The console from CBC Regina Studio 2, at its new home")]),
        ("A kid with a console",
         "The new owner was Tony Kuzub, Anthony Peter Kuzub, who ran a recording studio called High Voltage Recording. [ARCHIVIST: confirm the studio was in Saskatoon; the 2009 letter is addressed there.] "
         "He wrote on the site that he was a twenty-year-old kid. "
         "A console that size doesn't come with its paperwork. He needed the manuals to rewire it for his multitrack, "
         "so he started asking around. Then he put what he found on a website, under a name with a capital S at the end: "
         "the Ward-Beck Systems Preservation Society. He called himself its president. "
         "Its goal, in the site's own words: to keep vintage Ward-Beck equipment running and working "
         "by supplying a database of documentation, knowledge and support.",
         [("DOCUMENTS/Members/Tony/2003 - DOC - Take down - May 9 - 2003 - CBC - Tony Laying on Console.jpg", "Tony Kuzub on the console he had just bought, May 2003|36"),
          ("DOCUMENTS/Members/Tony/19xx - DOC - The move - May 14 - Moving - Tony Laying on frame.jpg", "Tony on the frame, the day it moved in, May 14, 2003|36"),
          ("DOCUMENTS/Members/Tony/2003 - DOC - the setup - May 19 - May 19 - 2003 - Full frontal.jpg", "Set up and wired, May 19, 2003|36"),
          ("DOCUMENTS/Members/Tony/19xx - DOC - Tony Console and Rack.jpg", "Tony's console and rack, from his members page"),
          ("DOCUMENTS/APK/wbs 001/19xx - DOC - DSC03076 copy.jpg", "M624 power supply panel on the Regina console")]),
        ("August 2003: the box from Toronto",
         "The first news entry is August 20, 2003. Eugene at Ward-Beck had written to say he'd look through the company's files. "
         "Nine days later a box arrived. 'Let's just say ten pounds of Ward-Beck manuals is a lot.' "
         "Monitor modules, meters, submasters, distribution amplifiers, power supplies: more than sixty titles. "
         "Inside was a gift, a prototype POD22 with glowing LED meters. [ARCHIVIST: the archive dates the POD22 to 2014; the 2003 news calls it a prototype.] "
         "Then the scanning started, one manual at a time, at night, between studio bookings. "
         "The M466 compressor manual alone was fifty pages. Each one went up as a PDF.",
         [("Modules/DYNAMICS/M466/1976 - M466 - P01 - Cover.jpg", "M466 compressor-limiter manual: fifty pages, scanned August 2003|36"),
          ("Products/PODS/POD22A/2014 - POD22A - Front.jpg", "POD22A, a later POD22: a prototype POD22 came in the box")]),
        ("The engineer who kept the files",
         "Eugene is Eugene L. Johnson. His initials, ELJ, are on eighty Ward-Beck drawings from 1976 to 1985, "
         "as draftsman, checker and engineer. "
         "By the time the society found him, he was the company's Managing Director. "
         "He's the reason so much of this archive exists at all. He sent manuals, pictures and documents, "
         "and the old site's thank-you list says it plainly: 'Eugene J. - MANY.' "
         "The man who once signed off the M470E functional diagram became the man who handed its manual to a stranger in Saskatchewan.",
         [("Modules/INPUT-PRE-AMPS/M470/1984 - 470-01-006 - M470E INPUT MODULE FUNCTIONAL DIAGRAM - DRN JP - ENG ELJ - ISS 1.jpg",
           "M470E functional diagram, engineer ELJ, 1984|17"),
          ("Modules/ROUTING/M468/1976 - 468-02-026 - M468N ASSIGN MODULE SCHEMATIC - DRN ELJ - ISS 1.jpg",
           "M468N assign module schematic, drawn by ELJ, 1976|9")]),
        ("The members",
         "Within weeks there was a members page. Each member was a console, or a rack, and the person keeping it going. "
         "Wayne Barron, whose console came from a thrift shop for 200 dollars. "
         "Lenny Milne, who bought an L2042 with sixteen M470 inputs and drove it home in an Astro van. He named it reBECKa. "
         "Douglas Walker of Walker Microphones, who used an L1202A transportable console to test microphones after repair, "
         "and lent its manual to be scanned. "
         "Frank Harrington at the University of Saskatchewan. Peter Trill at the SPARC antique radio museum. "
         "Mark Plancke's console from CBC Windsor. Richard's rack. Glenn Fricker's desk.",
         [("DOCUMENTS/Members/Wayne/19xx - DOC - MVC-029S.jpg", "Wayne Barron's console, from his members page"),
          ("DOCUMENTS/Members/Len/19xx - DOC - reBECKa 1.jpg", "reBECKa: Lenny Milne's L2042, from his members page"),
          ("DOCUMENTS/Members/Frank/19xx - DOC - Frank(1).jpg", "Frank Harrington, from his members page"),
          ("DOCUMENTS/Members/Mark/19xx - DOC - MeAtTheBoard-FullSize.jpg", "Mark Plancke at his board, from his members page"),
          ("DOCUMENTS/Members/Ian/19xx - DOC - Justin at console-0b.jpg", "Justin at the console, from Ian Auger's members page"),
          ("DOCUMENTS/Members/Ian/19xx - DOC - Wai-Man  Tony  calibrate.jpg", "Wai-Man and Tony calibrating, from Ian Auger's members page"),
          ("DOCUMENTS/Members/Louis Gagnon/19xx - DOC - 000 0633.jpg", "Louis Gagnon at his console, from the old site"),
          ("Consoles/1980-1989/1980-1989/1980 - 1980-1989 - L1202A - P01 - Cover.jpg", "L1202A transportable mixing console manual")]),
        ("Dr. Beck",
         "One member got a nickname. Dave Thomas, in Vancouver, became 'Dr. Beck', because he knew too much and had a prescription for everything. "
         "He'd taken apart a 32 by 16 console from a CBC television studio in Vancouver. The frame was too big to keep. "
         "So he cleaned the pots, replaced the switches, and built cases that held two modules each, with power supplies and phantom power. "
         "He widened the equalizer curves on M460 and M462 modules. "
         "His notes went on the maintenance page. Clean Penny and Giles faders gently, and never touch the cat's whisker wiper contacts.",
         [("DOCUMENTS/Members/Dave/19xx - DOC - WB24x8x2pic1.jpg", "Dave Thomas's console, before it was taken apart, from his members page"),
          ("DOCUMENTS/Members/Dave/19xx - DOC - WBSrackedM460Modules.jpg", "Racked pair of M460 modules, from Dave's members page"),
          ("DOCUMENTS/old website/Rackmounting/19xx - DOC - wbskit2.jpg", "Racked M461 mic preamp, from the old site's rack-mounting page")]),
        ("Racked, parted out, rescued",
         "That was the pattern after the consoles left the stations. A Ward-Beck desk can weigh over 650 pounds. "
         "Most were built for news and network TV, not stereo music. "
         "So many were parted out, and the modules were racked and sold one or two at a time. "
         "The site kept a rack-mounting page of good examples and bad ones, and a price guide of what modules were fetching. "
         "Tony also became what he called a protector. "
         "In 2004 a buyer in Nashville won a 48-channel console on eBay to track with. Tony warned him it had only six microphone preamps.",
         [("DOCUMENTS/old website/Rackmounting/19xx - DOC - WardBeckMn.jpg", "Racked modules, from the old site's rack-mounting page"),
          ("DOCUMENTS/old website/Consoles/19xx - DOC - L3242 - Ad.jpg", "L3242, from the old site's consoles page")]),
        ("The forum",
         "In May 2006 the site got a forum. Its boards were: consoles for sale, parts for sale, parts needed, technical support, "
         "rack mounting, my WBS console, and totally off topic. "
         "By the backup of May 2014 it held 467 members, 669 topics and 3,405 posts. "
         "[ARCHIVIST: how many of those members were spam accounts?] "
         "The FAQ had three questions. How do you move a Ward-Beck? "
         "'With a lot of friends, an insurance policy, polyurethane, tarps, duct tape, a spare tire and a lot of beer, for after the move.'",
         [("DOCUMENTS/Members/Forum/19xx - DOC - 718 c51641467c6c840430c845c15f1f98190e3d1020.jpg", "Posted to the forum: a Ward-Beck desk and the people around it"),
          ("DOCUMENTS/Members/Forum/19xx - DOC - 699 c88808303030d5eef6f470aac81c0b47eec49bf4.png", "Posted to the forum: at the console"),
          ("DOCUMENTS/Members/Tony/19xx - DOC - The move - May 14 - Moving - Helpers.jpg", "How do you move a Ward-Beck? With a lot of friends, May 14, 2003|36"),
          ("ADVERTISEMENTS/1971 - AD - wbsps - ad - broadcaster 1971 - ad.jpg", "'WBS is in the insurance business!', Broadcaster, 1971|4"),
          ("ADVERTISEMENTS/19xx - AD - wbsps - Rodger Beck_s bench lab.jpg", "Rodger Beck's bench, on the old site's history page")]),
        ("Permission, 2009",
         "On June 2, 2009, a letter came from Ward-Beck Systems in Toronto, signed by Eugene Johnson. "
         "It gave the society permission to post the pictures, manuals and data the company had supplied. "
         "'We appreciate your efforts to keep the vintage gear alive and working.' "
         "It also drew a line. Ward-Beck had no direct involvement in the society's operation. "
         "It signed off: 'Keep on trucking, as we said in the sixties.' "
         "That August, 48 more manuals went up. "
         "[ARCHIVIST: file the letter, and the 2003 photo of the box of manuals, into 2026 so they can be shown here.]",
         [("ADVERTISEMENTS/19xx - AD - wbsps - ad - weve moved.jpg", "'We've moved': Ward-Beck's change-of-address card"),
          ("DOCUMENTS/Photos/History/19xx - DOC - wbsps - ad - made to measure.jpg", "'Made to Measure!': from the site's history pictures")]),
        ("The domain that lapsed",
         "Keeping a site going takes time, and the news page says so often. 'I have a business to run.' "
         "In 2011 the old domain expired by accident. On August 3 the site came back at WBSps.ca. "
         "'Thank God Google updates often.' "
         "The plan for version three was a photo archive anyone could add to. "
         "A how-to for uploading laid out the albums: past products from 1967 to 2012, current products from 2013, the factory, "
         "legacy ads, and members. "
         "One account was set up for Warren Beck. "
         "[ARCHIVIST: Warren Beck's part, and whether he supplied the WSVN Miami drawings scanned March 20, 2012.]",
         [("PHOTOS/Photos/IMG_1287-2015-04-29.jpg", "Drawings photographed for the archive, 2015|48"),
          ("DOCUMENTS/RAW Photos/WBS BINDER SPINE PICTURES/19xx - DOC - IMG_2048-2013-04-08.jpg",
           "Binder spine: CTV 48 x 48 MicroCOM II, project 910251, photographed 2013|46")]),
        ("Back at Ward-Beck",
         "Then the story turned around. On April 8, 2013, the company's job binders were photographed on the shelf, spine by spine. "
         "There are 535 of those pictures now, and each spine names a job. "
         "Drawings came out under a desk lamp to be photographed. "
         "And the founder of the society was designing for Ward-Beck: board layouts marked ward-beck.com, a distribution rack drawing titled 'WBS Lobby' in 2014, "
         "and a 'Dinner Box' wired for four modules. "
         "[ARCHIVIST: Anthony's role at Ward-Beck and the years.] "
         "In those years he rebuilt WILMA, a console.",
         [("PHOTOS/Photos/2014-06-27-18.40.52.jpg", "Drawings under the lamp, 2014|47"),
          ("PHOTOS/Photos/Screen Shot 2014-11-18 at 8.35.39 AM.png", "'WBS Lobby V3.0' distribution rack, drawn by APK, 2014|47")]),
        ("WBSps projects: Antoinette and WSVN",
         "Some of the preservation happens on a workbench. Project 20091218 was called Antoinette, and it started as a ground-up resto-mod. "
         "The frame came apart, the harnesses were laced again, the modules went back in, and it lit up again. "
         "Among its modules were the M124 and the M412. [ARCHIVIST: confirm, noted as M4412.] "
         "In 2013 it got a new meter bridge, drawn in quarter-inch aluminium, belt sanded, brushed left to right. "
         "And at WSVN in Miami, a Ward-Beck television console was photographed in service, then photographed again as it came out.",
         [("Consoles/2000-2009/Antoinette - WBSps project/2009 - Antoinette - APK_20091218-Antoinette_016.jpg", "Antoinette, a WBSps project, 2009|42"),
          ("Consoles/2000-2009/Antoinette - WBSps project/2009 - Antoinette - APK_20091218-Antoinette_019.jpg", "Laced harnesses"),
          ("Consoles/2000-2009/Antoinette - WBSps project/2009 - Antoinette - APK_20091218-Antoinette_026.jpg", "Antoinette, lit"),
          ("Consoles/2000-2009/Antoinette - WBSps project/2013 - Antoinette - 20130929 - Antoinette Meter Bridge - R14.jpeg", "Antoinette meter bridge, 2013|46"),
          ("Consoles/1970-1979/WSVN/19xx - WSVN - news - ward beck audio console installed at WSVN in florida.jpg", "The console at WSVN, Miami"),
          ("Consoles/1970-1979/WSVN/19xx - WSVN - news - ward beck audio console being removed at WSVN in florida 001.jpg", "Coming out of WSVN")]),
        ("Keeping them working",
         "Preservation here means the gear still passes audio. "
         "One photo shows the 4-110 preamp and high-pass filter schematic from 1974, drawn by DM. "
         "On top of it sit two boards: a 4-110 and its replacement. [ARCHIVIST: confirm which board is the original.] "
         "Another sheet prices a console's restoration. Twenty-six faders cleaned. M470 and M472 modules recapped. "
         "Two and a half thousand feet of Mogami cable. And under value added: printed, scanned schematics of every module. "
         "[ARCHIVIST: which console this sheet is for.]",
         [("PHOTOS/Photos/IMG_5542-1024x764.jpg", "4-110 schematic with the board on top"),
          ("PHOTOS/Photos/WBS console Value copy 2.png", "A console's restoration, line by line"),
          ("PHOTOS/Drawings/1974 - 4-110-02-001 - 4-110 PRE-AMP HP FILTER SCHEMATIC - DRN DM - ISS 8.png",
           "4-110 pre-amp HP filter schematic, drawn by DM, 1974|7")]),
        ("Scanning days",
         "On May 22, 2017, the company's old NAB show photos and ads were photographed for the archive. "
         "In January 2021 Ward-Beck stopped manufacturing. "
         "That year an information sheet for RTO rack chassis, a factory-approved way to rack vintage modules, "
         "said they were supported by the Ward-Beck Systems Preservation Society. "
         "In March 2021 came six days of scanning: large drawings, a big pile of D-size sheets, eleven by seventeens, "
         "and a redo of what Sampson had scanned. [ARCHIVIST: confirm this is Chris Sampson.] "
         "In February 2022, drawings eleven by forty-eight inches.",
         [("ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_122029_015.jpg", "Old NAB photo, captured 2017|50"),
          ("ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_121429_010 - WBS sign.jpg", "The WBS sign out front, captured 2017|50"),
          ("ADVERTISEMENTS/NAB photos/19xx - AD - 20170522_121429_010 - R console.jpg", "R-series console: '3 sizes', captured 2017|50"),
          ("DOCUMENTS/RAW Photos/2021 Information sheets/19xx - DOC - RTO Racks Information Sheet.jpg",
           "RTO racks: 'supported by the Ward Beck Systems Preservation Society', 2021|54"),
          ("DOCUMENTS/RECENT SCANS/WBSps.ca - 20220208 - 11 x 48s/19xx - DOC - 2022-2-8-21-22-46.jpg",
           "M121 remote gain amplifier, scanned 2022|55")]),
        ("The module arranger: RTO-144",
         "A rack for vintage modules has one hard problem. Every Ward-Beck card keeps its signals on different pins of the same card edge: "
         "twenty-two contacts on top, A to Z underneath. The RTO-144 is the module arranger. "
         "Issue 1 puts the card edge across the middle of the board and a QTP connector at each end, "
         "with a block marked old and new and a switched 48-volt phantom feed. "
         "A jumper calculator sets it for each module. "
         "For Ward-Beck's fiftieth anniversary the RTO was offered through QuadTwistedPair.com. [ARCHIVIST: confirm the RTO and the fiftieth anniversary.] "
         "Two M460A input modules, racked side by side, in 2020.",
         [("Products/RTO/RTO-144/19xx - RTO-144 - ISS1 PCB layout.jpg", "RTO-144 issue 1: card edge, QTP-A and QTP-B"),
          ("Products/RTO/RTO-144/2020 - RTO-144 - Dual M460A rack.jpg", "Dual M460A in an RTO rack, 2020|53"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 09 RTO-144 connections M460A.png", "M460A on the RTO-144: every pin of the card edge"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 11 RTO-144 index.png", "RTO-144 connection sheets, module by module")]),
        ("Sorting it all",
         "By 2026 there were folders inside folders: the 2008 site, the forum, recent scans, members, the binders. "
         "So it was all sorted again, and the originals left exactly as they came in. "
         "Every drawing's title block was read: number, title, date, who drew it and who checked it. "
         "Every manual and scan was read into text, 27,076 pages, so all of it can be searched. "
         "Dates were found and files put on a timeline. The drawings were traced into vectors. "
         "Each model got its own page. On October 18, 2026, Ward-Beck's engineering drive arrived. "
         "[ARCHIVIST: who passed on the engineering drive.]",
         [("PHOTOS/Drawings/1973 - 1-120-02-001 - EXTENDED RANGE VU SCHEMATIC - DRN GEB - ISS 7.jpg",
           "Extended range VU schematic, drawn by GEB, 1973|6: one of the traced drawings"),
          ("DOCUMENTS/RECENT SCANS/WBSps.ca 20210320 - Scans/1970 - DOC - WBSps.ca 20210320 - Scans.jpg", "A 2021|54 scan, read and filed")]),
        ("A tour of the new site",
         "All of it lives on the new site. The front page is a binder spine: WBSps.ca, archive index, modules, consoles, parts, drawings, volume 2026. "
         "Search finds any file by name, model, year or the text read off it, and narrows by section, kind and decade. "
         "The Everything Finder goes further, into every distinct file in the collection. "
         "Products and consoles are filed the way Ward-Beck filed them, consoles by decade. "
         "Every model has a page. The M460A's page gives its type, its earliest dated evidence, its variants and its folder, "
         "and underneath, its circuit, drawn live from the RTO-144 connections: run the generator, turn the gain, watch the meter. "
         "The module simulator puts a front panel on screen, an M441M with its knobs, and shows the test signal on an oscilloscope and a spectrum. "
         "And the RTO-144 has its own sheets, one for each module.",
         [("PHOTOS/Site tour 2026/2026 - Site tour - 01 Home.png", "WBSps.ca, volume 2026|59"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 02 Search.png", "Archive search"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 03 Everything Finder.png", "Everything Finder"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 04 Products.png", "Products"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 06 Consoles.png", "Consoles, by decade"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 05 M460A page.png", "The M460A page, with its circuit"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 07 Module Simulator.png", "Module simulator: M441M"),
          ("PHOTOS/Site tour 2026/2026 - Site tour - 08 RTO-144 page.png", "The RTO-144 page")]),
        ("The people on the drawings",
         "The title blocks gave back the drafting room. 257 sets of initials. "
         "GEB, Gerry E. Bell, is on 600 drawings from 1972 to 1999. RB, Rodger Beck, checked drawings from 1968 to 1986. "
         "GP drew from 1970 all the way to 2013. [ARCHIVIST: check GP's 2013 date.] "
         "Only a few of those initials have a name yet. WKW is Wai Keung Wong, who drew and engineered the 1995 jobs, among them the dispatch system for the TTC. RBW is Robert W. White. MRW drew 474 drawings and is still just MRW. "
         "If you worked at Ward-Beck, or know who did, the archive wants to know.",
         [("PHOTOS/Drawings/1967 - 60-1 - INPUT TRANSFORMER TYPE 60-1 - DRN R BECK.png", "60-1 input transformer, drawn by R. Beck, 1967|0"),
          ("Consoles/1990-1999/950272 - TTC/1995 - 950272-01-001 - TTC DISPATCH -D- JACKFIELD POSITION FUNCTIONAL - DRN WKW - ENG WKW - ISS 2.jpg",
           "TTC dispatch jackfield, drawn and engineered by Wai Keung Wong (WKW), 1995|28"),
          ("PHOTOS/Drawings/1978 - 8-109-02-002 - 8-109A OUTPUT AMPLIFIER SCHEMATIC - DRN GEB - ENG MRW - ISS 1.jpg",
           "8-109A output amplifier: drawn by GEB, engineer MRW, 1978|11")]),
        ("Close: do you have one?",
         "Today the archive holds 14,908 files: 521 models, 310 jobs, from 1967 to 2021. And sixteen console lives. "
         "It's kept online with help from Arthur Bastos, Warren Beck, Catherine North Electronics, Mike Green, Gruning Audioworks, "
         "Anne Gutiw, Colleen and Eugene Johnson, Bill Kennedy, Mike Kuzub, John Jay Lawry, Tim Lee, Jason Long, "
         "Kevin Lyver and the Lyver family, Christopher Mackenzie, Tristan Miller, Phil Pelletier, QuadTwistedPair.com, "
         "GGGarth Richardson, Chris Sampson, Elizabeth Smith, Paul Steen and Hawksley Workman. "
         "If a Ward-Beck console, module or manual has passed through your hands, it has a next chapter. "
         "WBSps.ca. WBSps.Kuzub.com.",
         [("DOCUMENTS/Photos/History/19xx - DOC - wbsps - ad - communications in the digital world.jpg", "'Communications in the digital world'"),
          ("PHOTOS/Photos/19xx - WBS console in front of the WBS banner.jpg", "A Ward-Beck console under the WBS banner"),
          ("DOCUMENTS/APK/Wilma RAW/19xx - DOC - WILMA - monitor section.jpg", "Still working: WILMA's monitor section")]),
    ],
}

PULLS = {
    "Cold open": [("DOCUMENTS/Members/Tony", r"Take down|The move"), "DOCUMENTS/APK/2006-01-03 - consol"],
    "A kid with a console": [("DOCUMENTS/Members/Tony", r"setup|Laying|Console and Rack"), "DOCUMENTS/APK/wbs 001"],
    "August 2003": [("Products/PODS/POD22A", r"Front"), ("Modules/DYNAMICS/M466", r"P01 - Cover"), ("ADVERTISEMENTS", r"for the engineer|microcom\.jpg|significant audio")],
    "The engineer who kept the files": [("Modules/INPUT-PRE-AMPS/M470", r"ENG ELJ"), ("Modules/ROUTING/M468", r"ELJ"),
                                        ("PHOTOS/Drawings", r"DRN ELJ")],
    "The members": ["DOCUMENTS/Members/Wayne", "DOCUMENTS/Members/Len", "DOCUMENTS/Members/Ian", "DOCUMENTS/Members/Mark",
                    "DOCUMENTS/Members/Roverberg", "DOCUMENTS/Members/Frank"],
    "Dr. Beck": ["DOCUMENTS/Members/Dave", "DOCUMENTS/old website/Rackmounting"],
    "Racked, parted out": ["DOCUMENTS/old website/Rackmounting", "DOCUMENTS/old website/Consoles"],
    "The forum": ["DOCUMENTS/Members/Forum", ("DOCUMENTS/Members/Tony", r"Helpers|Shaw|Medge")],
    "Permission": [("ADVERTISEMENTS", r"weve moved"), "DOCUMENTS/Photos/History"],
    "The domain that lapsed": [("PHOTOS/Photos", r"2015-04-29"), "DOCUMENTS/RAW Photos/WBS BINDER SPINE PICTURES"],
    "Back at Ward-Beck": [("PHOTOS/Photos", r"2014-06-27|2015-09-03|Screen Shot 2014-11-18"),
                          "DOCUMENTS/RAW Photos/WBS BINDER SPINE PICTURES"],
    "WBSps projects": ["Consoles/2000-2009/Antoinette - WBSps project", ("Consoles/1970-1979/WSVN", r"news - ")],
    "Keeping them working": [("PHOTOS/Photos", r"IMG_5542|console Value"), ("PHOTOS/Drawings", r"4-110")],
    "Scanning days": [("ADVERTISEMENTS/NAB photos", r"20170522"), "DOCUMENTS/RAW Photos/2021 Information sheets",
                      "DOCUMENTS/RECENT SCANS/WBSps.ca - 20220208 - 11 x 48s", ("PHOTOS/Photos", r"^2022-2-")],
    "Sorting it all": [("PHOTOS/Drawings", r"DRN GEB"), "DOCUMENTS/RECENT SCANS/WBSps.ca 20210320 - Scans",
                       "DOCUMENTS/RECENT SCANS/WBSps.ca 20210321 - scans"],
    "The people on the drawings": [("PHOTOS/Drawings", r"R BECK|R\. Beck|DRN GEB|ELJ")],
    "Close": ["DOCUMENTS/Photos/History", "DOCUMENTS/APK/Wilma RAW"],
}

FILL = ["DOCUMENTS/APK/wbs 001", "DOCUMENTS/RAW Photos/WBS BINDER SPINE PICTURES", "ADVERTISEMENTS/NAB photos",
        ("PHOTOS/Photos", r"2015-04-29|2014-06-27")]

CIRCUITS = []
