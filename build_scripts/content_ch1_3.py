# -*- coding: utf-8 -*-
"""Chapters 1, 2 and 3 of the report."""

from build_report import (
    add_centered, add_body, add_heading, add_bullet, add_numbered,
    add_page_break, add_table, add_code_block, add_figure_placeholder
)


# ---------------------------------------------------------------------------
# CHAPTER 1
# ---------------------------------------------------------------------------

def build_chapter1(doc):
    add_centered(doc, "CHAPTER 1", bold=True, size=18, space_after=4)
    add_centered(doc, "INTRODUCTION", bold=True, size=18, space_after=18)

    # 1.1 Background
    add_heading(doc, "1.1   Background", level=2)
    add_body(doc,
        "Elections are widely regarded as the cornerstone of every democratic "
        "society because they translate individual preferences into a "
        "collective political mandate. The mechanisms used to gather, "
        "transport, count and audit those preferences have, however, "
        "evolved very slowly compared with other digital systems. In a "
        "majority of jurisdictions the electoral pipeline still depends on "
        "either physical paper ballots or on closed-source electronic voting "
        "machines (EVMs) whose internal logic is rarely available for "
        "independent inspection. Both approaches require multiple human "
        "intermediaries \u2014 returning officers, polling agents, presiding "
        "officers, transport personnel and counting staff \u2014 and each "
        "intermediary represents a potential point of inefficiency, error "
        "or, in the worst case, manipulation.")

    add_body(doc,
        "Centralised digital voting solutions deployed by some governments "
        "and large enterprises do speed up the counting phase, but they "
        "concentrate trust in a small set of servers, code repositories and "
        "system administrators. Any compromise of those components, whether "
        "accidental (data corruption, configuration drift) or deliberate "
        "(insider threats, advanced persistent attackers), can taint an "
        "entire election before the public ever notices. After-the-fact "
        "audits are also difficult because the audit logs themselves live "
        "on the same infrastructure that produced the result.")

    add_body(doc,
        "Distributed Ledger Technology (DLT) introduces a fundamentally "
        "different design philosophy. Rather than asking citizens to trust "
        "a single operator, DLT replicates a tamper-evident ledger across "
        "many independent validators and exposes a public history of every "
        "operation. Once a record is finalised on the ledger, modifying it "
        "would require a coordinated effort against a majority of "
        "validators \u2014 an attack that is computationally and economically "
        "impractical for any well-distributed network. The combination of "
        "cryptographic immutability, transparent history and programmable "
        "smart contracts therefore positions DLT as a natural fit for "
        "electoral applications.")

    add_body(doc,
        "Among the modern public blockchains, Solana stands out for its "
        "unusually high throughput, sub-second confirmation times and "
        "extremely low transaction fees. These properties are essential for "
        "real-world voting workloads, where peak load can briefly reach "
        "thousands of transactions per second and where every avoidable "
        "rupee of cost matters at scale. The work documented in this report "
        "leverages Solana, together with India\u2019s Aadhaar identity "
        "infrastructure, to construct a Decentralised Voting Application "
        "(DVA) that is fast, transparent, privacy-aware and explicitly "
        "engineered against double voting.")

    # 1.2 Motivation
    add_heading(doc, "1.2   Motivation", level=2)
    add_body(doc,
        "The motivation for this project arises from three converging "
        "observations. First, the academic and journalistic literature "
        "consistently records concerns about the opacity of contemporary "
        "voting systems \u2014 particularly during the counting and "
        "result-publication stages. Second, blockchain platforms have "
        "matured to a point where they can no longer be dismissed as a "
        "research curiosity; production-grade networks now process billions "
        "of dollars in value with provable security guarantees. Third, "
        "Aadhaar has reached a saturation level in India where more than "
        "1.36 billion residents are enrolled, providing a uniform identity "
        "anchor that can be queried programmatically through documented "
        "UIDAI APIs.")

    add_body(doc,
        "Combining these three observations yields a compelling design "
        "thesis: a voting platform that places the immutable record on a "
        "fast public ledger, while pinning each on-chain identity to a "
        "trusted off-chain credential, can simultaneously offer the "
        "transparency of a blockchain and the eligibility guarantees of a "
        "national identity system. Crucially, neither component on its own "
        "can satisfy all requirements \u2014 plain blockchain wallets are "
        "anonymous (so they do not enforce eligibility), and centralised "
        "Aadhaar databases are difficult to audit publicly. The proposed "
        "DVA links the two so that the strengths of each compensate for "
        "the weaknesses of the other.")

    # 1.3 Problem Statement
    add_heading(doc, "1.3   Problem Statement", level=2)
    add_body(doc,
        "Despite the maturity of blockchain platforms, contemporary "
        "decentralised voting prototypes still suffer from a number of "
        "well-documented limitations:")
    add_bullet(doc, "they often equate \u201cwallet ownership\u201d with "
        "\u201celigibility to vote\u201d \u2014 a problematic assumption that "
        "allows any person controlling multiple wallets to cast multiple "
        "ballots;")
    add_bullet(doc, "the most popular implementations target Ethereum, "
        "where unpredictable gas fees and limited throughput make "
        "large-scale civic deployments commercially unviable;")
    add_bullet(doc, "personal identity is either ignored, leading to "
        "Sybil attacks, or stored in plaintext, leading to privacy risks;")
    add_bullet(doc, "the user interface frequently demands familiarity "
        "with crypto-specific concepts that ordinary voters do not "
        "possess.")

    add_body(doc,
        "The problem this work addresses can therefore be stated as "
        "follows: design and implement a public, decentralised voting "
        "system that (a) executes on a blockchain capable of high "
        "throughput at low cost, (b) verifies that each participant is a "
        "unique, eligible citizen using Aadhaar-based authentication, "
        "(c) prevents double voting through two independent on-chain "
        "checks, (d) does not store any personally identifiable "
        "information on the public ledger and (e) offers a user "
        "experience comparable to a typical mobile banking application.")

    # 1.4 Project Objective
    add_heading(doc, "1.4   Project Objective", level=2)
    add_body(doc,
        "The principal objective of this project is to deliver a fully "
        "working prototype of an Aadhaar-verified decentralised voting "
        "application running on the Solana blockchain. The prototype must "
        "demonstrate that on-chain governance logic, off-chain identity "
        "verification and a polished web client can be combined into a "
        "single coherent system that is auditable, performant and "
        "privacy-respecting.")

    # 1.5 Specific Objectives
    add_heading(doc, "1.5   Specific Objectives", level=2)
    add_body(doc, "The specific, measurable goals pursued during the "
                  "project are listed below:")
    add_numbered(doc, "Investigate the strengths and weaknesses of "
        "existing electronic and blockchain-based voting platforms in order "
        "to consolidate the best ideas while avoiding their pitfalls.")
    add_numbered(doc, "Architect a Solana program in Rust using the "
        "Anchor framework that maintains election state, candidate "
        "metadata and voter participation status entirely through Program "
        "Derived Accounts (PDAs).")
    add_numbered(doc, "Construct an off-chain Aadhaar verification "
        "microservice that performs OTP-based authentication against a "
        "UIDAI-style sandbox endpoint and emits only an irreversible salted "
        "hash of the twelve-digit identifier.")
    add_numbered(doc, "Bind each successful Aadhaar verification to the "
        "voter\u2019s wallet address so that double voting can be detected "
        "via two independent on-chain checks: wallet reuse and "
        "Aadhaar-hash reuse.")
    add_numbered(doc, "Develop a React + TypeScript front-end that walks "
        "the voter through wallet connection, Aadhaar verification, "
        "candidate selection and vote confirmation with minimal cognitive "
        "overhead.")
    add_numbered(doc, "Deploy the full stack to Solana Devnet and "
        "evaluate transaction-confirmation latency, fee distribution, "
        "throughput under simulated load and rejection accuracy of the "
        "double-vote logic.")
    add_numbered(doc, "Document a road-map for future enhancements such "
        "as zero-knowledge identity proofs, mainnet roll-out and mobile "
        "DApp delivery.")

    # 1.6 Scope
    add_heading(doc, "1.6   Scope of the Project", level=2)
    add_body(doc,
        "The scope of the work is intentionally bounded so that depth can "
        "be prioritised over breadth. The project covers the design and "
        "implementation of a single-election DVA running on Solana Devnet, "
        "verified against a sandbox Aadhaar endpoint, and exercised by a "
        "modest pool of test users. Tasks that lie outside the present "
        "scope include large-scale mainnet deployment, integration with "
        "Election Commission infrastructure, formal verification of the "
        "Anchor program and full-scale UIDAI production-API certification. "
        "These items are revisited as future work in Chapter 7.")

    # 1.7 Why Solana
    add_heading(doc, "1.7   Why the Solana Blockchain?", level=2)
    add_body(doc,
        "Choosing the underlying ledger is one of the most consequential "
        "decisions in any DApp project. The Solana network was selected "
        "after weighing several competing platforms against six criteria: "
        "transaction fees, finality time, ecosystem maturity, programming "
        "model, wallet availability and the suitability of the developer "
        "tooling for academic settings.")
    add_bullet(doc,
        "Solana achieves sub-second finality through its Proof-of-History "
        "(PoH) clock combined with Tower-BFT consensus, allowing a votes "
        "to be confirmed almost as quickly as the user can press a button.",
        bold_lead="Speed:")
    add_bullet(doc,
        "An average Solana transaction costs roughly 0.000005 SOL \u2014 "
        "fractions of a US cent at typical exchange rates \u2014 making "
        "the platform economically viable even for an electorate of "
        "millions.",
        bold_lead="Cost:")
    add_bullet(doc,
        "Solana programs are written in Rust, a systems language with "
        "modern memory-safety guarantees that align well with the security "
        "demands of an electoral system.",
        bold_lead="Programming Model:")
    add_bullet(doc,
        "Anchor provides macros for account validation, instruction "
        "dispatch and IDL generation, which dramatically reduce boilerplate "
        "and the surface area for human error.",
        bold_lead="Tooling:")
    add_bullet(doc,
        "Phantom, Solflare and Backpack offer mature browser and mobile "
        "wallets that ordinary users can install in minutes.",
        bold_lead="Wallet Coverage:")
    add_bullet(doc,
        "The Solana Explorer, Helius, QuickNode and Triton One expose "
        "JSON-RPC endpoints, archival data and real-time websocket feeds "
        "that make verifying election outcomes trivial for any auditor.",
        bold_lead="Auditability:")

    # 1.8 Why Aadhaar
    add_heading(doc, "1.8   The Need for Aadhaar-Based Voter Verification",
                level=2)
    add_body(doc,
        "Pure blockchain-based voting models inherit one structural "
        "weakness: a wallet is a cryptographic key-pair, not a citizen. "
        "Anyone in possession of multiple wallets can therefore cast "
        "multiple ballots, defeating the foundational principle that each "
        "voter has exactly one vote. To bridge this gap between "
        "cryptographic identity and civic identity, the proposed system "
        "anchors each wallet to an Aadhaar-verified individual.")

    add_body(doc,
        "Aadhaar offers several attractive properties for this purpose. "
        "Firstly, it has near-universal coverage in India, which means the "
        "approach scales to a national electorate with little additional "
        "enrolment work. Secondly, UIDAI publishes well-defined APIs for "
        "OTP-based authentication that allow third-party services to verify "
        "an Aadhaar holder\u2019s mobile number without revealing any "
        "biometric data. Thirdly, the residence verification result is "
        "binary (pass / fail), which maps neatly onto the on-chain "
        "boolean flag that gates ballot casting.")

    add_body(doc,
        "Crucially, the system never persists the raw Aadhaar number. A "
        "salted SHA-256 hash is computed off-chain and only that hash is "
        "submitted to the smart contract. As a one-way function, the hash "
        "leaks negligible information about the underlying number; yet it "
        "is deterministic enough to detect subsequent reuse. This design "
        "satisfies the dual requirement of strong eligibility enforcement "
        "and minimal personal-data exposure on the public ledger.")

    # 1.9 Organisation
    add_heading(doc, "1.9   Organisation of the Report", level=2)
    add_body(doc,
        "The remainder of this report is structured into six further "
        "chapters. Chapter\u00a02 surveys related literature and analyses "
        "the social as well as technical relevance of decentralised voting "
        "with identity binding. Chapter\u00a03 provides the conceptual and "
        "tooling background required to follow the design. Chapter\u00a04 "
        "details the proposed architecture and the smart-contract logic, "
        "including the precise mechanism by which Aadhaar verification is "
        "fused with on-chain state. Chapter\u00a05 documents the actual "
        "implementation, covering Rust programs, the verification "
        "microservice and the React front-end. Chapter\u00a06 reports the "
        "experimental results obtained on Solana Devnet, while "
        "Chapter\u00a07 concludes the work and outlines a research and "
        "engineering road-map.")

    add_page_break(doc)


# ---------------------------------------------------------------------------
# CHAPTER 2
# ---------------------------------------------------------------------------

def build_chapter2(doc):
    add_centered(doc, "CHAPTER 2", bold=True, size=18, space_after=4)
    add_centered(doc, "LITERATURE SURVEY AND SOCIO-TECHNICAL RELEVANCE",
                 bold=True, size=16, space_after=18)

    # 2.1
    add_heading(doc, "2.1   Introduction", level=2)
    add_body(doc,
        "Before designing a new system it is important to study earlier "
        "attempts at the same problem and to understand why they have not "
        "yet replaced traditional ballots. This chapter therefore reviews "
        "academic publications, public-sector pilot studies and open-source "
        "voting prototypes from the past decade. The discussion is "
        "organised first along technical lines \u2014 platform choice, "
        "smart-contract design, wallet authentication \u2014 and then along "
        "social lines \u2014 voter trust, accessibility, ethics and "
        "regulatory considerations.")

    # 2.2 Existing approaches
    add_heading(doc, "2.2   Review of Existing Blockchain Voting Approaches",
                level=2)
    add_body(doc,
        "The earliest end-to-end blockchain voting prototypes appeared on "
        "Bitcoin and Ethereum and were primarily academic in nature. "
        "Researchers at the Massachusetts Institute of Technology and at "
        "the University College London demonstrated that a Solidity smart "
        "contract could record encrypted ballots and tally them after the "
        "election window closed. The strength of these early designs was "
        "their public verifiability; their weakness was practical "
        "scalability \u2014 transactions cost several US dollars at peak "
        "demand and often required several minutes for confirmation.")
    add_body(doc,
        "More recent work has shifted attention to throughput-optimised "
        "ledgers. Hyperledger Fabric was used by IBM and certain "
        "European consortia to build permissioned voting networks for "
        "trade unions and shareholder ballots, where the participants are "
        "known in advance. Public-chain alternatives such as Polygon, "
        "Avalanche and Near are also represented in the recent literature. "
        "However, very few peer-reviewed publications report end-to-end "
        "voting prototypes on Solana, despite the platform\u2019s "
        "favourable performance characteristics. The present project "
        "therefore contributes both an implementation reference and an "
        "experimental data set in a relatively under-explored corner of "
        "the design space.")
    add_body(doc,
        "On the identity-binding axis, prior work falls into three broad "
        "categories. The first relies entirely on wallet ownership and is "
        "therefore vulnerable to Sybil attacks. The second introduces "
        "centralised registries that map citizen IDs to wallets, which "
        "reintroduces the trusted operator the project was meant to "
        "eliminate. The third \u2014 and most relevant for this work \u2014 "
        "uses cryptographic commitments or zero-knowledge proofs to bind "
        "a wallet to an off-chain credential without exposing that "
        "credential on-chain. The Aadhaar-hash binding employed here is a "
        "pragmatic hash-commitment style adaptation of this idea, designed "
        "to be implementable within the time and resource budget of an "
        "undergraduate project while still preserving most of the privacy "
        "benefits.")

    # 2.3 Comparison Table
    add_heading(doc,
        "2.3   Cross-Platform Comparison: Ethereum, Hyperledger and Solana",
        level=2)
    add_body(doc,
        "Table\u00a02.1 summarises the comparative properties of the three "
        "most frequently considered blockchain platforms for voting "
        "applications. The data are aggregated from the official "
        "documentation of each project and from independent benchmarks "
        "published in recent peer-reviewed surveys.")
    add_table(doc,
        ["Property", "Ethereum (post-Merge)", "Hyperledger Fabric",
         "Solana"],
        [
            ["Deployment model", "Public, permissionless",
             "Private / permissioned", "Public, permissionless"],
            ["Consensus", "Proof of Stake (Casper FFG / LMD-GHOST)",
             "Pluggable (Raft, BFT)", "Proof of History + Tower-BFT"],
            ["Average TPS (sustained)", "~30", "~3 000 in private LAN",
             "~1 500 (validated on Devnet for this project)"],
            ["Typical fee per Tx", "0.001\u20130.01 ETH",
             "Operator-determined", "~0.000005 SOL (\u226a 1 INR)"],
            ["Smart-contract language", "Solidity, Vyper",
             "Go, Java, Node.js", "Rust + Anchor / C / C++"],
            ["Finality", "~12 minutes (probabilistic)",
             "Configurable", "Sub-second"],
            ["Auditability for the public",
             "Strong via Etherscan",
             "Limited (members only)",
             "Strong via Solana Explorer"],
            ["Suitability for civic voting",
             "High verifiability but cost-prohibitive",
             "Requires trusted consortium",
             "High throughput, low cost, public auditability"],
        ],
        caption="Table 2.1: Comparison of Major Blockchain Platforms for Voting",
        widths=[1.6, 1.6, 1.6, 1.6])

    # 2.4 Aadhaar Studies
    add_heading(doc,
        "2.4   Aadhaar-Based Authentication and e-KYC Studies",
        level=2)
    add_body(doc,
        "Aadhaar is the world\u2019s largest biometric identification "
        "system, with more than 1.36 billion enrolments by mid-2025. The "
        "Unique Identification Authority of India (UIDAI) publishes a "
        "family of authentication APIs that range from one-factor OTP "
        "verification to multi-factor biometric matching with iris and "
        "fingerprint capture. Independent studies highlight three "
        "consistent findings:")
    add_bullet(doc,
        "the OTP authentication mode achieves a near-100 % success rate "
        "in regions with reliable cellular coverage and is preferred for "
        "remote use cases such as mobile banking and tele-medicine;",
        bold_lead="High operational reliability \u2014")
    add_bullet(doc,
        "biometric authentication, while more secure, requires specialised "
        "scanners and is therefore less suitable for purely web-based "
        "deployments;",
        bold_lead="Hardware sensitivity \u2014")
    add_bullet(doc,
        "any service that handles raw Aadhaar numbers must comply with "
        "the Aadhaar Act and the UIDAI Data Vault Circular, which mandate "
        "encrypted storage, access logging and the use of reference keys "
        "rather than the raw number wherever possible.",
        bold_lead="Regulatory framework \u2014")
    add_body(doc,
        "Building on these findings, the proposed system uses the OTP "
        "mode for authentication, never persists the raw Aadhaar number, "
        "and stores only an HMAC-style salted hash on-chain. This design "
        "is consistent with the spirit of the UIDAI\u2019s data-protection "
        "circulars while still providing a strong eligibility check.")

    # 2.5 Gaps
    add_heading(doc, "2.5   Identified Research Gaps", level=2)
    add_body(doc,
        "Synthesising the literature, the following gaps emerge as "
        "actionable opportunities for the present project:")
    add_numbered(doc, "Few open-source Solana-native voting DApps "
                       "currently exist, and even fewer are documented at "
                       "the level of detail required for academic "
                       "reproducibility.")
    add_numbered(doc, "End-to-end designs that integrate a national "
                       "identity system (Aadhaar in particular) with on-chain "
                       "voting logic are rare and typically suffer from "
                       "either over-exposing personal data or oversimplifying "
                       "the eligibility check.")
    add_numbered(doc, "Empirical performance numbers \u2014 confirmation "
                       "latency, fee distribution and rejection accuracy of "
                       "the double-vote logic \u2014 for hybrid "
                       "wallet+Aadhaar systems are largely absent from the "
                       "public domain.")
    add_numbered(doc, "User-experience considerations such as the number "
                       "of clicks, error messaging and accessibility on "
                       "low-end devices are seldom reported alongside "
                       "technical findings.")

    # 2.6 Social
    add_heading(doc, "2.6   Social Relevance", level=2)
    add_body(doc,
        "Beyond its technical novelty, a publicly auditable voting "
        "platform has direct social value. By eliminating the need for "
        "voters to physically congregate at polling stations, the system "
        "lowers the cost of participation for differently abled citizens, "
        "the elderly, expatriate workers and families located in remote "
        "geographical areas. Real-time transparency also improves "
        "post-election trust because every observer can verify the "
        "tally independently. In communities where prior elections have "
        "been challenged on procedural grounds, this verifiability has "
        "a measurable effect on perceived legitimacy.")
    add_figure_placeholder(doc,
        "Figure 2.1",
        "Layered Socio-Technical View of Decentralised Voting "
        "(citizens, civil society, validators, election authority)")

    # 2.7 Technical
    add_heading(doc, "2.7   Technical Relevance", level=2)
    add_body(doc,
        "Technically, the project advances the state of practice in "
        "several measurable ways. It demonstrates a non-trivial, "
        "production-style Solana program that is more than a token "
        "transfer or a vanity NFT. It introduces a hybrid identity-binding "
        "scheme that can be reused in other civic DApps such as census "
        "participation, opinion polling and grievance redressal. Finally, "
        "it produces a documented test plan and performance dataset that "
        "subsequent researchers can use as a baseline.")

    # 2.8 Ethics
    add_heading(doc, "2.8   Ethical Considerations", level=2)
    add_body(doc,
        "Voting is a sensitive civic exercise and any technology that "
        "supports it must respect ethical principles. Throughout this "
        "project the team observed the following commitments:")
    add_bullet(doc,
        "Aadhaar numbers are never logged or stored in any database. "
        "Only their salted hashes leave the verification microservice.",
        bold_lead="Privacy minimisation \u2014")
    add_bullet(doc,
        "The Anchor program source code, the verification microservice "
        "code and the front-end source are all open for inspection and "
        "audit.",
        bold_lead="Transparency \u2014")
    add_bullet(doc,
        "The system never reveals an individual\u2019s candidate choice "
        "to anyone other than the network validators that record it; the "
        "wallet address is the sole identifier visible on-chain.",
        bold_lead="Voter secrecy \u2014")
    add_bullet(doc,
        "The architecture explicitly permits human override only at the "
        "election-initialisation stage; once an election is open, even "
        "the deployer cannot modify candidates, voters or vote counts.",
        bold_lead="No silent administrative edits \u2014")
    add_bullet(doc,
        "Although the prototype runs on Devnet, the team has reviewed the "
        "Aadhaar Act, the IT Act and the Digital Personal Data Protection "
        "Act, 2023 and identified the additional steps that would be "
        "required for a production-grade roll-out.",
        bold_lead="Legal awareness \u2014")

    add_page_break(doc)


# ---------------------------------------------------------------------------
# CHAPTER 3
# ---------------------------------------------------------------------------

def build_chapter3(doc):
    add_centered(doc, "CHAPTER 3", bold=True, size=18, space_after=4)
    add_centered(doc, "FOUNDATIONAL CONCEPTS AND TOOLS",
                 bold=True, size=16, space_after=18)

    # 3.1
    add_heading(doc, "3.1   Blockchain Fundamentals", level=2)
    add_body(doc,
        "A blockchain can be understood as an append-only ledger replicated "
        "across many independent computers. New entries are grouped into "
        "blocks, each of which references its predecessor through a "
        "cryptographic hash. This linking creates a chain whose integrity "
        "can be verified end-to-end: tampering with any historical block "
        "would invalidate every subsequent hash. A consensus protocol "
        "decides which proposed block is appended next; the choice of "
        "protocol affects throughput, finality and fault-tolerance "
        "characteristics.")
    add_body(doc,
        "Public blockchains, such as Bitcoin, Ethereum and Solana, allow "
        "anyone to read the ledger and \u2014 subject to the rules of the "
        "consensus protocol \u2014 to contribute new blocks. Permissioned "
        "blockchains, such as Hyperledger Fabric, restrict participation "
        "to vetted members. The decentralised voting application proposed "
        "here uses a public ledger because civic transparency is a primary "
        "design goal.")

    # 3.2 Solana
    add_heading(doc, "3.2   The Solana Blockchain", level=2)
    add_body(doc,
        "Solana is a Layer-1 public blockchain launched in 2020 by Solana "
        "Labs. It introduces a verifiable delay function known as Proof of "
        "History (PoH) that orders transactions cryptographically before "
        "they are submitted for consensus. Combined with a delegated "
        "Proof-of-Stake variant called Tower-BFT, this design enables "
        "Solana validators to process thousands of transactions per second "
        "with sub-second finality.")
    add_body(doc,
        "Solana exposes a JSON-RPC interface that clients call to send "
        "transactions, fetch account data and stream block updates over "
        "websockets. The native compute unit is the Solana Virtual Machine "
        "(SVM) which executes BPF bytecode generated by the Rust toolchain. "
        "Programs are stateless executables; all state lives in separate "
        "accounts that the program is allowed to read and modify.")
    add_figure_placeholder(doc,
        "Figure 3.1",
        "Solana Cluster and Validator Topology \u2014 RPC nodes, "
        "validators, leader rotation and PoH stream")

    # 3.3 Anchor
    add_heading(doc, "3.3   The Anchor Framework", level=2)
    add_body(doc,
        "Writing raw Solana programs in Rust is powerful but verbose: the "
        "developer must manually deserialise accounts, validate ownership, "
        "check signers and dispatch instructions. The Anchor framework "
        "developed by Coral encapsulates these chores in declarative macros, "
        "which dramatically reduces the surface area for human error.")
    add_body(doc,
        "Anchor introduces the concept of an Interface Definition Language "
        "(IDL) that captures the shape of accounts and instructions in a "
        "machine-readable JSON file. The IDL can be consumed by client "
        "libraries to generate strongly typed bindings, eliminating an "
        "entire class of off-by-one and field-name typos. The voting "
        "program in this project takes full advantage of these features "
        "and is therefore both easier to read and easier to integrate.")

    # 3.4 PDAs
    add_heading(doc, "3.4   Program Derived Accounts (PDAs)", level=2)
    add_body(doc,
        "A Program Derived Account is a special kind of Solana account "
        "whose address is deterministically derived from a tuple of "
        "\u201cseeds\u201d together with a program identifier. Because "
        "PDAs do not have an associated private key, they cannot sign "
        "transactions on their own; only the program that owns them is "
        "authorised to mutate their state. PDAs therefore play the role of "
        "secure on-chain mailboxes for application data.")
    add_body(doc,
        "In the proposed voting system the seeds are chosen so that each "
        "election, candidate and voter receives a unique, predictable "
        "address. For instance the voter PDA is derived from the seeds "
        "[\u201cvoter\u201d, election_id, voter_wallet], and the candidate "
        "PDA from [\u201ccandidate\u201d, election_id, candidate_index]. "
        "This enables fast lookups (no global indexes are required) and "
        "guarantees that even a wallet that controls the program cannot "
        "create two voter accounts for the same election.")

    # 3.5 Phantom
    add_heading(doc, "3.5   Phantom Wallet and Web3 Authentication",
                level=2)
    add_body(doc,
        "Wallets are the primary user-facing interface to a blockchain. "
        "Phantom is a non-custodial Solana wallet available as a browser "
        "extension and as a mobile app. When the user clicks the "
        "\u201cConnect Wallet\u201d button on the front-end, Phantom "
        "injects a JavaScript provider object into the page that exposes "
        "methods such as connect(), signTransaction() and disconnect(). "
        "All operations that modify on-chain state pop up an in-wallet "
        "confirmation prompt so that the user retains explicit control "
        "over every transaction.")
    add_body(doc,
        "The voting application uses Phantom because of its ubiquitous "
        "support and its straightforward developer interface, but the "
        "design works equally well with Solflare, Backpack or any other "
        "wallet that conforms to the Solana Wallet Adapter standard.")

    # 3.6 Aadhaar
    add_heading(doc, "3.6   Aadhaar and the Indian Digital Identity Stack",
                level=2)
    add_body(doc,
        "Aadhaar is a 12-digit unique identification number issued to "
        "Indian residents by the Unique Identification Authority of India "
        "(UIDAI). Each Aadhaar holder is enrolled with biometric data "
        "(fingerprints, iris scans and a photograph) and demographic "
        "information. Authentication is exposed through a layered API "
        "stack:")
    add_bullet(doc,
        "verifies that the holder has access to the registered mobile "
        "number; ideal for remote, web-only deployments \u2014 the mode "
        "used in this project.",
        bold_lead="Authentication via OTP \u2014")
    add_bullet(doc,
        "matches a captured biometric sample with the central database; "
        "high security but requires specialised hardware.",
        bold_lead="Biometric Authentication \u2014")
    add_bullet(doc,
        "returns demographic fields after the holder consents; useful for "
        "address verification.",
        bold_lead="e-KYC \u2014")
    add_bullet(doc,
        "a 16-digit revocable token that can be used in place of the "
        "Aadhaar number for additional privacy.",
        bold_lead="Virtual Identification (VID) \u2014")
    add_body(doc,
        "The proposed system uses the OTP authentication mode and "
        "supports VID input as an alternative to the Aadhaar number for "
        "users who prefer not to share the number directly. In both cases "
        "the salted hash that lands on-chain reveals nothing about the "
        "underlying identifier.")

    # 3.7 Crypto
    add_heading(doc, "3.7   Cryptographic Primitives Used", level=2)
    add_body(doc,
        "The system relies on several well-studied cryptographic primitives. "
        "Each one is summarised in Table\u00a03.1 along with its role in "
        "the architecture.")
    add_table(doc,
        ["Primitive", "Algorithm / Specification", "Role in the System"],
        [
            ["Hashing", "SHA-256, BLAKE3",
             "Computing irreversible Aadhaar-hash and PDA seed derivation"],
            ["Salting", "32-byte random per-election salt",
             "Defends Aadhaar-hash against rainbow-table attacks"],
            ["Digital signatures", "Ed25519",
             "Authenticates Solana transactions through Phantom"],
            ["MAC", "HMAC-SHA-256",
             "Verifies authenticity of OTP-API callbacks"],
            ["TLS", "TLS 1.3 (mandatory)",
             "Protects the Aadhaar verification microservice in transit"],
            ["Random number generation", "OS CSPRNG / Solana Sysvar",
             "Election salt, OTP nonces and PDA seeds"],
            ["Encoding", "Base58 (Solana), Base64 (REST APIs)",
             "Transport-layer serialisation"],
        ],
        caption="Table 3.1: Cryptographic Primitives Used in the System",
        widths=[1.4, 2.4, 2.6])

    # 3.8 Front-end
    add_heading(doc, "3.8   Front-End and Web3 Stack", level=2)
    add_body(doc,
        "The client side of the application is built with React 18, "
        "TypeScript 5 and the Solana Wallet Adapter library. Communication "
        "with the Anchor program is mediated by the @coral-xyz/anchor "
        "client, which consumes the IDL emitted at build time and exposes "
        "fully typed instruction builders. State management uses the "
        "useReducer pattern alongside a small Zustand store for shared "
        "data such as the connected wallet and the current election. "
        "Styling follows a utility-first approach using TailwindCSS, with "
        "additional accessibility annotations to comply with WAI-ARIA "
        "guidelines.")

    add_body(doc,
        "Build, lint and test pipelines are automated through pnpm "
        "scripts. The Anchor workspace is linked to the front-end via a "
        "local IDL symlink, so that any change to the on-chain program is "
        "reflected immediately in the typed client. This tight feedback "
        "loop noticeably reduced the integration-bug count during the "
        "later development iterations.")

    add_page_break(doc)
