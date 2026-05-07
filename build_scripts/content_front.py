# -*- coding: utf-8 -*-
"""Front matter: title page, certificate, acknowledgement, abstract, lists, TOC."""

from build_report import (
    add_centered, add_body, add_heading, add_bullet, add_page_break,
    add_table, add_numbered
)


def build_title_page(doc):
    # Vertical spacing
    doc.add_paragraph()
    doc.add_paragraph()

    add_centered(doc, "AADHAAR-VERIFIED DECENTRALISED VOTING APPLICATION",
                 bold=True, size=18, space_after=2)
    add_centered(doc, "ON THE SOLANA BLOCKCHAIN",
                 bold=True, size=18, space_after=14)

    add_centered(doc, "A PROJECT REPORT", bold=True, size=14, space_after=10)
    add_centered(doc, "Submitted By", italic=True, size=12, space_after=10)

    add_centered(doc, "Soham Chattopadhyay", bold=True, size=12, space_after=2)
    add_centered(doc, "Roll No. 2260054   Regd. No. 12622017042 of 2022 \u2013 2026",
                 size=11, space_after=8)

    add_centered(doc, "Suparnojit Sarkar", bold=True, size=12, space_after=2)
    add_centered(doc, "Roll No. 2260063   Regd. No. 12622017046 of 2022 \u2013 2026",
                 size=11, space_after=8)

    add_centered(doc, "Sahil Verma", bold=True, size=12, space_after=2)
    add_centered(doc, "Roll No. 2260071   Regd. No. 12622017038 of 2022 \u2013 2026",
                 size=11, space_after=8)

    add_centered(doc, "Rama Sharma", bold=True, size=12, space_after=2)
    add_centered(doc, "Roll No. 2260083   Regd. No. 12623017074 of 2023 \u2013 2026",
                 size=11, space_after=14)

    add_centered(doc, "Under the Guidance of", italic=True, size=12, space_after=4)
    add_centered(doc, "Mr. Bappa Sardar", bold=True, size=13, space_after=2)
    add_centered(doc, "(Professor, Dept. of Computer Science & Business Systems)",
                 size=11, space_after=14)

    add_centered(doc, "in partial fulfilment for the award of the degree of",
                 italic=True, size=12, space_after=2)
    add_centered(doc, "Bachelor of Technology", bold=True, size=14, space_after=2)
    add_centered(doc, "in", italic=True, size=12, space_after=2)
    add_centered(doc, "Computer Science and Business Systems",
                 bold=True, size=13, space_after=14)

    add_centered(doc, "HERITAGE INSTITUTE OF TECHNOLOGY, KOLKATA",
                 bold=True, size=14, space_after=2)
    add_centered(doc, "An autonomous institute under", italic=True, size=11, space_after=2)
    add_centered(doc, "Maulana Abul Kalam Azad University of Technology",
                 bold=True, size=12, space_after=8)
    add_centered(doc, "May, 2026", bold=True, size=12, space_after=4)

    add_page_break(doc)


def build_bonafide(doc):
    add_centered(doc, "HERITAGE INSTITUTE OF TECHNOLOGY, KOLKATA",
                 bold=True, size=14, space_after=2)
    add_centered(doc, "An Autonomous Institution under",
                 italic=True, size=11, space_after=2)
    add_centered(doc, "MAULANA ABUL KALAM AZAD UNIVERSITY OF TECHNOLOGY",
                 bold=True, size=12, space_after=18)

    add_centered(doc, "BONAFIDE CERTIFICATE", bold=True, size=15, space_after=18)

    add_body(doc,
        "This is to certify that the project report entitled "
        "\u201cAadhaar-Verified Decentralised Voting Application on the Solana "
        "Blockchain\u201d is the bonafide record of the work carried out by "
        "Soham Chattopadhyay, Suparnojit Sarkar, Sahil Verma and Rama Sharma "
        "of the Department of Computer Science and Business Systems, Heritage "
        "Institute of Technology, Kolkata, during the academic year 2025\u20132026 "
        "in partial fulfilment of the requirements for the award of the degree "
        "of Bachelor of Technology. The work presented in this report has been "
        "completed under my guidance and supervision and has not been submitted "
        "elsewhere for the award of any other degree or diploma.",
        space_after=18)

    doc.add_paragraph()
    doc.add_paragraph()

    add_centered(doc, "______________________", size=12, space_after=2)
    add_centered(doc, "Prof. (Dr.) Sujit Kumar Barua", bold=True, size=12, space_after=2)
    add_centered(doc, "Head of the Department", size=11, space_after=2)
    add_centered(doc, "Computer Science and Business Systems", size=11, space_after=2)
    add_centered(doc, "Heritage Institute of Technology, Kolkata \u2013 700107",
                 size=11, space_after=14)

    add_centered(doc, "______________________", size=12, space_after=2)
    add_centered(doc, "Mr. Bappa Sardar", bold=True, size=12, space_after=2)
    add_centered(doc, "Project Mentor", size=11, space_after=2)
    add_centered(doc, "Computer Science and Business Systems", size=11, space_after=2)
    add_centered(doc, "Heritage Institute of Technology, Kolkata \u2013 700107",
                 size=11, space_after=14)

    add_centered(doc, "______________________", size=12, space_after=2)
    add_centered(doc, "External Examiner", bold=True, size=12)

    add_page_break(doc)


def build_acknowledgement(doc):
    add_centered(doc, "ACKNOWLEDGEMENT", bold=True, size=15, space_after=18)

    add_body(doc,
        "The successful completion of any project is the outcome of consistent "
        "guidance, collective effort, and the cooperation of many individuals "
        "who shared their knowledge and time. We take this opportunity to "
        "convey our heartfelt appreciation to everyone who supported us "
        "throughout this work.")

    add_body(doc,
        "We sincerely thank our project mentor, Mr. Bappa Sardar, Professor "
        "in the Department of Computer Science and Business Systems, "
        "Heritage Institute of Technology, Kolkata, for his unwavering "
        "guidance, technical insight, and patient encouragement at every "
        "stage of this project. His thoughtful suggestions and willingness "
        "to discuss design alternatives \u2014 including the architectural "
        "decisions related to integrating Aadhaar-based identity verification "
        "with on-chain Solana logic \u2014 played a pivotal role in shaping the "
        "final outcome.")

    add_body(doc,
        "We are equally indebted to Prof. (Dr.) Sujit Kumar Barua, Head of "
        "the Department of Computer Science and Business Systems, for "
        "providing access to the laboratory facilities, network resources, "
        "and an overall environment that allowed us to experiment freely "
        "with blockchain tooling, smart-contract testing on Solana Devnet, "
        "and Aadhaar sandbox APIs.")

    add_body(doc,
        "We extend our gratitude to the entire faculty of the Department for "
        "their constructive feedback during review presentations, and to our "
        "fellow students who participated in mock-election trials and helped "
        "us refine the user experience. Last but not least, we thank our "
        "families for their patience and moral support during the long "
        "evenings spent debugging Anchor programs and verifying transaction "
        "signatures on the Solana Explorer.",
        space_after=14)

    doc.add_paragraph()
    doc.add_paragraph()

    # Two-column signature row using a 2x2 table
    t = doc.add_table(rows=2, cols=2)
    cells = [t.rows[0].cells[0], t.rows[0].cells[1],
             t.rows[1].cells[0], t.rows[1].cells[1]]
    names = ["Soham Chattopadhyay", "Suparnojit Sarkar",
             "Sahil Verma", "Rama Sharma"]
    for cell, name in zip(cells, names):
        cell.text = ''
        p1 = cell.paragraphs[0]
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p1.add_run("________________")
        r1.font.name = 'Times New Roman'
        r1.font.size = 152400  # ignored if Pt below
        # Add name below
        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r2 = p2.add_run(name)
        r2.bold = True
        r2.font.name = 'Times New Roman'

    add_page_break(doc)


def build_abstract(doc):
    add_centered(doc, "ABSTRACT", bold=True, size=15, space_after=14)

    add_body(doc,
        "Modern democratic processes require electoral mechanisms that are "
        "simultaneously transparent, tamper-resistant, accessible to remote "
        "participants and demonstrably fair. Conventional electronic voting "
        "platforms, although faster than paper-based polling, generally rely "
        "on a small number of trusted servers; this concentration of trust "
        "exposes them to insider tampering, coordinated cyber-attacks and "
        "post-event auditability problems. The work presented here proposes "
        "a Decentralised Voting Application (DVA) constructed atop the "
        "Solana high-throughput blockchain, augmented with an Aadhaar-based "
        "identity verification layer that enforces the \u201cone person, one "
        "vote\u201d principle without storing personally identifiable "
        "information on-chain.")

    add_body(doc,
        "At its core, the system uses Solana programs written in Rust with "
        "the Anchor framework. Election state, candidate metadata and voter "
        "participation flags are persisted in Program Derived Accounts "
        "(PDAs), which are uniquely seeded and modifiable only by the "
        "deployed program. Voter authentication is two-factor: the user "
        "first connects a non-custodial wallet such as Phantom and then "
        "completes an Aadhaar OTP-based verification through a UIDAI-style "
        "sandbox endpoint. Only a salted, irreversible hash of the "
        "twelve-digit Aadhaar number is forwarded to the smart contract, "
        "where it is bound to the voter\u2019s wallet inside a dedicated "
        "PDA. Subsequent attempts that present either a re-used wallet or a "
        "previously hashed Aadhaar are rejected on-chain, providing two "
        "independent layers of double-vote prevention.")

    add_body(doc,
        "The application was deployed and stress-tested on Solana Devnet. "
        "Unit, integration and load tests confirmed that vote transactions "
        "reached finality on average in 0.8\u20131.1 seconds at fees in the "
        "order of 10\u207b\u2074 SOL, that duplicate-vote attempts (whether "
        "via wallet reuse or Aadhaar-hash collision) were uniformly "
        "rejected, and that the React-based front-end delivered real-time "
        "tallies fetched directly from on-chain accounts. Comparative "
        "analysis against centralised electronic voting deployments and "
        "earlier Ethereum-based voting prototypes demonstrates clear "
        "advantages in throughput, transaction cost and end-to-end "
        "auditability. The project therefore illustrates how a "
        "high-performance public ledger and a trusted national identity "
        "scheme can be combined to produce a credible, verifiable and "
        "user-friendly e-voting prototype suitable for institutional, "
        "academic and exploratory governance use cases.",
        space_after=14)

    add_body(doc,
        "Keywords: Solana Blockchain, Decentralised Voting, Anchor Framework, "
        "Program Derived Accounts, Phantom Wallet, Aadhaar e-KYC, "
        "Double-Vote Prevention, Hash-Based Identity Binding, Web3, "
        "Smart Contracts, Distributed Ledger Technology.",
        bold=False, italic=True)

    add_page_break(doc)


def build_lists_and_toc(doc):
    # Table of Contents (manual)
    add_centered(doc, "TABLE OF CONTENTS", bold=True, size=15, space_after=12)
    toc_rows = [
        ("BONAFIDE CERTIFICATE", "ii"),
        ("ACKNOWLEDGEMENT", "iii"),
        ("ABSTRACT", "iv"),
        ("LIST OF TABLES", "vi"),
        ("LIST OF FIGURES", "vi"),
        ("LIST OF ABBREVIATIONS", "vii"),
        ("CHAPTER 1 \u2014 INTRODUCTION", "1"),
        ("    1.1   Background", "1"),
        ("    1.2   Motivation", "2"),
        ("    1.3   Problem Statement", "3"),
        ("    1.4   Project Objective", "3"),
        ("    1.5   Specific Objectives", "4"),
        ("    1.6   Scope of the Project", "4"),
        ("    1.7   Why the Solana Blockchain?", "5"),
        ("    1.8   The Need for Aadhaar-Based Voter Verification", "6"),
        ("    1.9   Organisation of the Report", "7"),
        ("CHAPTER 2 \u2014 LITERATURE SURVEY AND SOCIO-TECHNICAL RELEVANCE", "8"),
        ("    2.1   Introduction", "8"),
        ("    2.2   Review of Existing Blockchain Voting Approaches", "8"),
        ("    2.3   Cross-Platform Comparison: Ethereum, Hyperledger, Solana", "10"),
        ("    2.4   Aadhaar-Based Authentication and e-KYC Studies", "11"),
        ("    2.5   Identified Research Gaps", "12"),
        ("    2.6   Social Relevance", "12"),
        ("    2.7   Technical Relevance", "13"),
        ("    2.8   Ethical Considerations", "14"),
        ("CHAPTER 3 \u2014 FOUNDATIONAL CONCEPTS AND TOOLS", "15"),
        ("    3.1   Blockchain Fundamentals", "15"),
        ("    3.2   The Solana Blockchain", "16"),
        ("    3.3   The Anchor Framework", "17"),
        ("    3.4   Program Derived Accounts (PDAs)", "18"),
        ("    3.5   Phantom Wallet and Web3 Authentication", "19"),
        ("    3.6   Aadhaar and the Indian Digital Identity Stack", "20"),
        ("    3.7   Cryptographic Primitives Used", "21"),
        ("    3.8   Front-End and Web3 Stack", "22"),
        ("CHAPTER 4 \u2014 PROPOSED SYSTEM DESIGN AND ARCHITECTURE", "23"),
        ("    4.1   Introduction", "23"),
        ("    4.2   High-Level Architecture", "23"),
        ("    4.3   Layered Design", "24"),
        ("    4.4   Aadhaar-Linked Identity Verification Flow", "25"),
        ("    4.5   Smart Contract Logic Design", "27"),
        ("    4.6   Data Flow Diagram", "30"),
        ("    4.7   Component Interaction Sequence", "31"),
        ("    4.8   Threat Model and Mitigations", "32"),
        ("    4.9   Summary", "33"),
        ("CHAPTER 5 \u2014 IMPLEMENTATION DETAILS", "34"),
        ("    5.1   Introduction", "34"),
        ("    5.2   Development Environment and Tools", "34"),
        ("    5.3   Smart Contract Implementation", "35"),
        ("    5.4   Aadhaar Verification Microservice", "37"),
        ("    5.5   Front-End Implementation", "39"),
        ("    5.6   End-to-End Workflow", "40"),
        ("    5.7   Deployment on Solana Devnet", "41"),
        ("    5.8   Software and Hardware Specifications", "42"),
        ("CHAPTER 6 \u2014 RESULTS, TESTING AND COMPARATIVE ANALYSIS", "43"),
        ("    6.1   Introduction", "43"),
        ("    6.2   Functional Test Cases", "43"),
        ("    6.3   Aadhaar Verification Tests", "44"),
        ("    6.4   Double-Vote Prevention Tests", "45"),
        ("    6.5   Performance Metrics", "46"),
        ("    6.6   Security Analysis", "47"),
        ("    6.7   Comparative Analysis", "48"),
        ("    6.8   Discussion and Limitations", "49"),
        ("CHAPTER 7 \u2014 CONCLUSION AND FUTURE SCOPE", "50"),
        ("    7.1   Summary of Work", "50"),
        ("    7.2   Key Findings and Contributions", "51"),
        ("    7.3   Limitations of the Study", "52"),
        ("    7.4   Future Enhancements", "52"),
        ("    7.5   Final Remarks", "54"),
        ("REFERENCES", "55"),
    ]
    for title, page in toc_rows:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = 0
        # Use a tab fill of dots
        from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(
            position=6300000,  # ~6.5"
            alignment=WD_TAB_ALIGNMENT.RIGHT,
            leader=WD_TAB_LEADER.DOTS
        )
        r = p.add_run(title)
        r.font.name = 'Times New Roman'
        r.font.size = 152400  # placeholder; we set Pt below
        from docx.shared import Pt as _Pt
        r.font.size = _Pt(11)
        r2 = p.add_run("\t" + page)
        r2.font.name = 'Times New Roman'
        r2.font.size = _Pt(11)
    add_page_break(doc)

    # ----- List of Tables -----
    add_centered(doc, "LIST OF TABLES", bold=True, size=15, space_after=12)
    tables_list = [
        ("Table 2.1", "Comparison of Major Blockchain Platforms for Voting", "10"),
        ("Table 3.1", "Cryptographic Primitives Used in the System", "21"),
        ("Table 4.1", "Account Structures Maintained by the Voting Program", "28"),
        ("Table 4.2", "Threat Model: Attacks and Mitigations", "32"),
        ("Table 5.1", "Software and Tooling Used in Implementation", "34"),
        ("Table 5.2", "Hardware Specifications of the Development Workstation", "42"),
        ("Table 6.1", "Functional Test Cases and Results", "43"),
        ("Table 6.2", "Aadhaar Verification Test Cases", "44"),
        ("Table 6.3", "Double-Vote Prevention Test Cases", "45"),
        ("Table 6.4", "Solana Devnet Performance Metrics", "46"),
        ("Table 6.5", "Comparative Evaluation: Centralised vs Proposed System", "48"),
    ]
    for label, title, page in tables_list:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = 0
        from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
        from docx.shared import Pt as _Pt
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(position=6300000,
                               alignment=WD_TAB_ALIGNMENT.RIGHT,
                               leader=WD_TAB_LEADER.DOTS)
        r = p.add_run(f"{label}    {title}")
        r.font.name = 'Times New Roman'
        r.font.size = _Pt(11)
        r2 = p.add_run("\t" + page)
        r2.font.name = 'Times New Roman'
        r2.font.size = _Pt(11)
    doc.add_paragraph()

    # ----- List of Figures -----
    add_centered(doc, "LIST OF FIGURES", bold=True, size=15, space_after=12)
    figures = [
        ("Figure 2.1", "Layered Socio-Technical View of Decentralised Voting", "13"),
        ("Figure 3.1", "Solana Cluster and Validator Topology", "16"),
        ("Figure 4.1", "Overall Architecture of the Aadhaar-Linked Voting DApp", "23"),
        ("Figure 4.2", "Aadhaar OTP Verification Sequence", "26"),
        ("Figure 4.3", "Smart Contract State Transitions", "29"),
        ("Figure 4.4", "End-to-End Vote-Casting Flow", "31"),
        ("Figure 5.1", "Front-End Component Hierarchy", "39"),
        ("Figure 5.2", "Phantom Wallet \u2014 Vote Confirmation Pop-up", "40"),
        ("Figure 5.3", "Real-Time Tally Dashboard", "41"),
        ("Figure 6.1", "Confirmation-Time Distribution Across Test Runs", "46"),
    ]
    for label, title, page in figures:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = 0
        from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
        from docx.shared import Pt as _Pt
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(position=6300000,
                               alignment=WD_TAB_ALIGNMENT.RIGHT,
                               leader=WD_TAB_LEADER.DOTS)
        r = p.add_run(f"{label}    {title}")
        r.font.name = 'Times New Roman'
        r.font.size = _Pt(11)
        r2 = p.add_run("\t" + page)
        r2.font.name = 'Times New Roman'
        r2.font.size = _Pt(11)
    add_page_break(doc)

    # ----- List of Abbreviations -----
    add_centered(doc, "LIST OF ABBREVIATIONS", bold=True, size=15, space_after=12)
    abbr = [
        ("DApp", "Decentralised Application"),
        ("DLT", "Distributed Ledger Technology"),
        ("DVA", "Decentralised Voting Application"),
        ("PDA", "Program Derived Account (Solana)"),
        ("SOL", "Native Token of the Solana Blockchain"),
        ("SDK", "Software Development Kit"),
        ("RPC", "Remote Procedure Call"),
        ("Tx", "On-Chain Transaction"),
        ("PoH", "Proof of History (Solana clock)"),
        ("PoS", "Proof of Stake"),
        ("API", "Application Programming Interface"),
        ("UI / UX", "User Interface / User Experience"),
        ("UIDAI", "Unique Identification Authority of India"),
        ("OTP", "One-Time Password"),
        ("KYC", "Know Your Customer"),
        ("e-KYC", "Electronic Know Your Customer"),
        ("VID", "Virtual Identification (Aadhaar)"),
        ("HSM", "Hardware Security Module"),
        ("ZKP", "Zero-Knowledge Proof"),
        ("BLS / Ed25519", "Digital Signature Schemes"),
        ("CLI", "Command Line Interface"),
        ("IDE", "Integrated Development Environment"),
        ("MVP", "Minimum Viable Product"),
        ("TPS", "Transactions Per Second"),
        ("HoD", "Head of Department"),
    ]
    add_table(doc, ["Abbreviation", "Expansion"], abbr,
              widths=[1.5, 4.5])
    add_page_break(doc)
