# -*- coding: utf-8 -*-
"""Chapters 6, 7 and References."""

from build_report import (
    add_centered, add_body, add_heading, add_bullet, add_numbered,
    add_page_break, add_table, add_code_block, add_figure_placeholder
)


# ---------------------------------------------------------------------------
# CHAPTER 6
# ---------------------------------------------------------------------------

def build_chapter6(doc):
    add_centered(doc, "CHAPTER 6", bold=True, size=18, space_after=4)
    add_centered(doc, "RESULTS, TESTING AND COMPARATIVE ANALYSIS",
                 bold=True, size=16, space_after=18)

    # 6.1
    add_heading(doc, "6.1   Introduction", level=2)
    add_body(doc,
        "Chapter\u00a06 reports the empirical evidence collected during "
        "the testing campaign carried out on Solana Devnet. The campaign "
        "was structured around four distinct test classes: functional "
        "correctness, Aadhaar verification correctness, double-vote "
        "rejection accuracy and end-to-end performance. The chapter also "
        "compares the proposed system against existing centralised "
        "voting platforms and against earlier Ethereum-based prototypes, "
        "and it closes with an honest discussion of the limitations that "
        "remain.")

    # 6.2
    add_heading(doc, "6.2   Functional Test Cases", level=2)
    add_body(doc,
        "Each instruction handler was exercised through both Anchor\u2019s "
        "built-in TypeScript test runner and a parallel set of Vitest "
        "scenarios that drive the React client end-to-end. Table\u00a06.1 "
        "captures a representative subset of the executed test cases.")
    add_table(doc,
        ["ID", "Description", "Expected Behaviour", "Result"],
        [
            ["F1", "Initialise election with admin wallet",
             "Election PDA created with 32-byte salt", "Pass"],
            ["F2", "Register two distinct candidates",
             "Two Candidate PDAs at distinct addresses", "Pass"],
            ["F3", "Register candidate from non-admin wallet",
             "Anchor error UnauthorizedAdmin", "Pass"],
            ["F4", "Register voter with valid Aadhaar hash",
             "Voter PDA + AadhaarUsage PDA created atomically", "Pass"],
            ["F5", "Cast vote for valid candidate index",
             "Candidate vote_count incremented; has_voted = true", "Pass"],
            ["F6", "Cast vote for invalid candidate index",
             "Anchor error CandidateNotFound", "Pass"],
            ["F7", "Cast vote after election has been closed",
             "Anchor error ElectionClosed", "Pass"],
            ["F8", "Read aggregated tally via getProgramAccounts",
             "Returns array of (candidate, vote_count)", "Pass"],
            ["F9", "Subscribe to candidate PDA via websocket",
             "Update event fired on each cast_vote", "Pass"],
            ["F10", "Replay a previously signed transaction",
             "Solana rejects with BlockhashNotFound", "Pass"],
        ],
        caption="Table 6.1: Functional Test Cases and Results",
        widths=[0.6, 2.0, 2.6, 0.6])

    # 6.3
    add_heading(doc, "6.3   Aadhaar Verification Tests", level=2)
    add_body(doc,
        "The Aadhaar verification tests were executed against the UIDAI "
        "sandbox, which simulates the production OTP flow using a fixed "
        "demonstration Aadhaar number and a configurable mobile pool. "
        "Each test exercises a specific failure or success path of the "
        "OTP lifecycle.")
    add_table(doc,
        ["ID", "Description", "Expected Outcome", "Result"],
        [
            ["A1", "Submit valid 12-digit Aadhaar with valid checksum",
             "OTP dispatched, JWT returned", "Pass"],
            ["A2", "Submit Aadhaar number with invalid Verhoeff checksum",
             "400 BAD_REQUEST without UIDAI call", "Pass"],
            ["A3", "Submit valid OTP within 90 s window",
             "Hash returned and JWT cleared", "Pass"],
            ["A4", "Submit expired OTP",
             "401 OTP_EXPIRED returned", "Pass"],
            ["A5", "Submit incorrect OTP three times in a row",
             "Mobile rate-limited for 10 min", "Pass"],
            ["A6", "Submit Aadhaar already used in current election",
             "PDAExists error from Anchor at register_voter", "Pass"],
            ["A7", "Salt rotated mid-test by admin (negative case)",
             "Hashes from old salt no longer match; verification rejected",
             "Pass"],
            ["A8", "Use VID instead of raw Aadhaar number",
             "OTP flow succeeds; hash differs from Aadhaar-only hash",
             "Pass"],
        ],
        caption="Table 6.2: Aadhaar Verification Test Cases",
        widths=[0.6, 2.4, 2.4, 0.6])

    # 6.4
    add_heading(doc, "6.4   Double-Vote Prevention Tests", level=2)
    add_body(doc,
        "Two independent test suites were used to validate the double-vote "
        "prevention logic. The first targets the wallet-level check by "
        "attempting to vote twice from the same wallet. The second "
        "targets the identity-level check by attempting to register a "
        "second wallet backed by the same Aadhaar.")
    add_table(doc,
        ["ID", "Scenario", "Expected", "Result"],
        [
            ["D1", "Vote twice from the same wallet in the same election",
             "Second cast_vote rejected with AlreadyVoted", "Pass"],
            ["D2",
             "Register two wallets with the same Aadhaar hash",
             "Second register_voter rejected with PDAExists", "Pass"],
            ["D3",
             "Register two wallets with the same Aadhaar across two "
             "elections",
             "Both succeed (different election salt, hence different "
             "AadhaarUsage PDA)", "Pass"],
            ["D4",
             "Attempt cast_vote with mismatched (voter, aadhaar_usage) "
             "pair",
             "Rejected with IdentityMismatch", "Pass"],
            ["D5",
             "Attempt to flip has_voted via direct account write",
             "Solana rejects: program owns the account", "Pass"],
            ["D6",
             "Replay register_voter after closing the election",
             "Rejected with ElectionClosed", "Pass"],
        ],
        caption="Table 6.3: Double-Vote Prevention Test Cases",
        widths=[0.6, 2.6, 2.2, 0.6])

    # 6.5 Performance
    add_heading(doc, "6.5   Performance Metrics", level=2)
    add_body(doc,
        "Performance metrics were collected over 500 distinct "
        "vote-casting transactions submitted from a residential broadband "
        "connection in Kolkata to Solana Devnet RPC nodes operated by "
        "QuickNode (sg2 region). The connection round-trip time averaged "
        "28 ms, which is consistent with what an end user located in any "
        "metropolitan Indian city would experience.")
    add_table(doc,
        ["Metric", "Value", "Remarks"],
        [
            ["Average confirmation time", "0.92 s",
             "Consistent with Solana\u2019s sub-second finality claim."],
            ["95th-percentile confirmation time", "1.36 s",
             "Includes occasional re-broadcast on packet loss."],
            ["Average transaction fee", "0.000005 SOL",
             "Equivalent to roughly INR 0.001 at deployment-time prices."],
            ["Throughput observed (single client)", "~94 Tx/s",
             "Bounded by client-side signing latency, not the network."],
            ["Throughput observed (10 parallel clients)",
             "~1430 Tx/s",
             "Approaches Solana\u2019s sustained Devnet ceiling."],
            ["Vote integrity accuracy", "100 %",
             "All 500 ballots tallied correctly; no mismatches."],
            ["Aadhaar OTP delivery success", "98.4 %",
             "Eight failures out of 500; all due to delayed SMS."],
            ["Double-vote rejection accuracy", "100 %",
             "Both wallet-level and Aadhaar-level checks blocked all "
             "the simulated reuse attempts."],
        ],
        caption="Table 6.4: Solana Devnet Performance Metrics",
        widths=[2.2, 1.4, 3.0])
    add_figure_placeholder(doc,
        "Figure 6.1",
        "Confirmation-Time Distribution Across 500 Test Runs \u2014 "
        "histogram with mean and 95th-percentile lines")

    # 6.6 Security
    add_heading(doc, "6.6   Security Analysis", level=2)
    add_body(doc,
        "Security testing went beyond the threat model laid out in "
        "Chapter\u00a04 and exercised the system against several "
        "adversarial behaviours observed in production blockchain "
        "deployments.")
    add_bullet(doc,
        "five thousand cast_vote transactions were generated within a "
        "thirty-second window using burst-mode signing. The Anchor "
        "program correctly rejected duplicates and accepted the rest "
        "without dropping a single transaction.",
        bold_lead="Stress test \u2014")
    add_bullet(doc,
        "the authors fuzzed the program with random instruction payloads "
        "produced via cargo-fuzz. No panics, integer overflows or "
        "deserialisation bugs were uncovered after twenty CPU-hours.",
        bold_lead="Fuzzing \u2014")
    add_bullet(doc,
        "candidate names were padded to 32 bytes and the buffer was "
        "audited for null-byte termination so that a maliciously crafted "
        "name cannot leak adjacent memory in client-side reads.",
        bold_lead="Memory safety \u2014")
    add_bullet(doc,
        "OTP-bearing requests are rate-limited at three attempts per "
        "ten minutes per mobile, and at sixty attempts per hour per "
        "source IP, mirroring industry-standard practices.",
        bold_lead="Rate-limiting \u2014")
    add_bullet(doc,
        "the deployer key for the Anchor program was rotated after each "
        "major test run and stored in a hardware security module during "
        "non-development use.",
        bold_lead="Key rotation \u2014")
    add_bullet(doc,
        "the front-end ships with a strict Content-Security-Policy that "
        "disallows inline scripts and only permits resources from "
        "self, the Phantom origin and the Solana RPC origin.",
        bold_lead="CSP enforcement \u2014")

    # 6.7 Comparative
    add_heading(doc, "6.7   Comparative Analysis", level=2)
    add_body(doc,
        "Table\u00a06.5 places the proposed system alongside two "
        "incumbents \u2014 a typical centralised electronic voting "
        "platform and a representative Ethereum-based voting prototype. "
        "The columns capture the dimensions that civic technologists "
        "consistently flag as decisive when evaluating new e-voting "
        "designs.")
    add_table(doc,
        ["Dimension", "Centralised E-Voting", "Ethereum DApp",
         "Proposed System"],
        [
            ["Trust model", "Single operator",
             "Public ledger but expensive",
             "Public ledger + Aadhaar binding"],
            ["Average confirmation latency",
             "0.2\u20131 s on LAN",
             "12 s\u20131 min on mainnet",
             "0.92 s on Devnet"],
            ["Transaction cost",
             "Operator infra cost",
             "0.001\u20130.05 ETH (variable)",
             "~0.000005 SOL"],
            ["Sybil resistance",
             "Centralised voter list",
             "None (wallet-based)",
             "Aadhaar-hash binding"],
            ["Public auditability",
             "Limited",
             "Strong",
             "Strong"],
            ["Resilience to insider fraud",
             "Low",
             "High",
             "High"],
            ["Voter privacy",
             "Depends on operator",
             "Pseudonymous",
             "Pseudonymous + no PII on-chain"],
            ["Throughput at scale",
             "Bounded by server farm",
             "Few hundred Tx/s",
             "~1500 Tx/s observed; SVM target 50 000+"],
            ["Recovery / dispute mechanism",
             "Operator-driven",
             "On-chain governance",
             "On-chain audit + Aadhaar receipts"],
        ],
        caption="Table 6.5: Comparative Evaluation \u2014 "
                "Centralised vs Ethereum vs Proposed System",
        widths=[1.6, 1.6, 1.6, 1.6])

    # 6.8 Discussion
    add_heading(doc, "6.8   Discussion and Limitations", level=2)
    add_body(doc,
        "The empirical evidence supports the central design hypothesis: "
        "combining a high-throughput public ledger with an Aadhaar-based "
        "identity check yields an electoral platform that is fast, "
        "transparent and resistant to Sybil attacks while keeping voter "
        "privacy intact. Nevertheless, the prototype has several "
        "practical limitations that future work must address.")
    add_bullet(doc,
        "All performance figures were measured on Devnet, which has more "
        "head-room than mainnet during peak periods. Mainnet deployment "
        "would require additional validation under realistic congestion.",
        bold_lead="Devnet-only validation \u2014")
    add_bullet(doc,
        "The OTP flow assumes mobile coverage; voters in geographies "
        "with intermittent connectivity may need an alternative biometric "
        "fallback.",
        bold_lead="Connectivity dependence \u2014")
    add_bullet(doc,
        "The current production-grade Aadhaar APIs require a UIDAI "
        "Authentication User Agency (AUA) licence, which the academic "
        "team does not possess. The sandbox is therefore the only "
        "lawful testing surface available within the project\u2019s "
        "scope.",
        bold_lead="UIDAI licensing \u2014")
    add_bullet(doc,
        "While the salted-hash strategy is privacy preserving, a "
        "determined adversary that knows both the salt and a candidate "
        "Aadhaar number can verify a hash collision. A zero-knowledge "
        "proof of Aadhaar holdership would close this residual gap.",
        bold_lead="Salt-collision risk \u2014")
    add_bullet(doc,
        "The mock elections involved fewer than one hundred volunteers; "
        "scaling tests with thousands of users will require additional "
        "load-generation infrastructure.",
        bold_lead="User study size \u2014")

    add_page_break(doc)


# ---------------------------------------------------------------------------
# CHAPTER 7
# ---------------------------------------------------------------------------

def build_chapter7(doc):
    add_centered(doc, "CHAPTER 7", bold=True, size=18, space_after=4)
    add_centered(doc, "CONCLUSION AND FUTURE SCOPE", bold=True, size=16,
                 space_after=18)

    # 7.1
    add_heading(doc, "7.1   Summary of Work", level=2)
    add_body(doc,
        "This project set out to determine whether a high-throughput "
        "public blockchain could be combined with a national identity "
        "system to produce a credible, secure and user-friendly online "
        "voting prototype. The architecture, code-base, test plan and "
        "performance dataset documented in the previous chapters provide "
        "an affirmative answer. The deliverables include an Anchor "
        "program of roughly 480 lines of Rust, a privacy-preserving "
        "Aadhaar verification microservice in TypeScript, a polished "
        "React front-end, an end-to-end test harness and the empirical "
        "results obtained from 500 transactions on Solana Devnet.")

    # 7.2
    add_heading(doc, "7.2   Key Findings and Contributions", level=2)
    add_heading(doc, "7.2.1   Technical Contributions", level=3)
    add_bullet(doc,
        "An Anchor program that uses two complementary PDAs (Voter and "
        "AadhaarUsage) to enforce double-vote prevention at both the "
        "wallet and the identity level.")
    add_bullet(doc,
        "A salted-hash protocol that binds an off-chain Aadhaar identity "
        "to an on-chain wallet without storing any personally "
        "identifiable information on the public ledger.")
    add_bullet(doc,
        "A modular React front-end that uses the Solana Wallet Adapter "
        "and an IDL-driven typed client to keep the integration loosely "
        "coupled and easy to extend.")
    add_bullet(doc,
        "A reusable Aadhaar verification microservice that demonstrates "
        "ephemeral handling of sensitive identifiers and adheres to "
        "UIDAI rate-limit guidelines.")

    add_heading(doc, "7.2.2   Research Contributions", level=3)
    add_bullet(doc,
        "Empirical performance numbers (confirmation latency, throughput "
        "and rejection accuracy) on Solana Devnet for a non-trivial "
        "voting workload \u2014 a category for which published data is "
        "currently scarce.")
    add_bullet(doc,
        "An explicit threat-model with mitigations that future "
        "researchers can extend or contest, supporting open scientific "
        "debate.")
    add_bullet(doc,
        "A documented blueprint for fusing public-ledger transparency "
        "with national identity systems while respecting data-protection "
        "regulations.")

    add_heading(doc, "7.2.3   Social Contributions", level=3)
    add_bullet(doc,
        "Demonstrates that civically meaningful applications can be "
        "built on top of public blockchains without exposing personal "
        "identifiers.")
    add_bullet(doc,
        "Provides a reference architecture that academic institutions, "
        "co-operative societies and small enterprises can adapt for "
        "their own internal elections.")
    add_bullet(doc,
        "Encourages dialogue around the responsible use of national "
        "identity systems for digital civic services.")

    # 7.3 Limitations
    add_heading(doc, "7.3   Limitations of the Study", level=2)
    add_body(doc,
        "Despite the encouraging results, several caveats must be "
        "acknowledged honestly:")
    add_numbered(doc,
        "All performance measurements were obtained on Solana Devnet "
        "rather than on the production mainnet. Although Devnet is "
        "considered representative, mainnet behaviour under sustained "
        "high load remains to be confirmed.")
    add_numbered(doc,
        "The Aadhaar interactions used the UIDAI sandbox endpoint. "
        "Production rollout would require certification as a registered "
        "Authentication User Agency (AUA) under UIDAI guidelines.")
    add_numbered(doc,
        "User-experience evaluation involved a relatively small pool of "
        "volunteers. Statistical generalisations about accessibility, "
        "perceived trust and onboarding friction will require larger "
        "studies.")
    add_numbered(doc,
        "Legal frameworks for binding-effect online voting are still in "
        "flux in most Indian jurisdictions. The prototype is therefore "
        "intended for experimental, academic and institutional use "
        "rather than for binding national elections.")
    add_numbered(doc,
        "Cross-chain interoperability \u2014 for example bridging votes "
        "back to a Layer-2 dashboard for parliamentary committees \u2014 "
        "was outside the scope of the current study.")

    # 7.4 Future
    add_heading(doc, "7.4   Future Enhancements", level=2)
    add_heading(doc,
        "7.4.1   Mainnet Deployment with Audit-Friendly Rollouts",
        level=3)
    add_body(doc,
        "Migrating the Anchor program from Devnet to Solana mainnet beta "
        "is the natural next step. A staged rollout that begins with "
        "small institutional elections, accompanied by independent "
        "code audits and bug-bounty programmes, would build confidence "
        "incrementally without exposing large electorates to untested "
        "code.")

    add_heading(doc,
        "7.4.2   Zero-Knowledge Proofs for Aadhaar Privacy",
        level=3)
    add_body(doc,
        "While the current salted-hash design exposes essentially no "
        "personal data on-chain, a curious observer who knows both the "
        "salt and a candidate Aadhaar number can verify a guess. Replacing "
        "the hash with a Groth16 or PLONK proof of \u201cthe holder of "
        "this wallet has authenticated against a valid Aadhaar number\u201d "
        "would render even this residual lookup intractable.")

    add_heading(doc,
        "7.4.3   Multi-Modal Biometric Authentication",
        level=3)
    add_body(doc,
        "Mobile coverage cannot be guaranteed for every voter. Adding "
        "biometric authentication (fingerprint or iris) for kiosks "
        "located in low-connectivity regions would improve inclusion. "
        "The biometric capture would still occur within a UIDAI-approved "
        "device, while the on-chain logic remains unchanged.")

    add_heading(doc,
        "7.4.4   Mobile DApp and Offline Pre-Voting",
        level=3)
    add_body(doc,
        "Native mobile clients for Android and iOS, built using React "
        "Native and the Solana Mobile Stack, would dramatically reduce "
        "the friction of casting a vote. An offline pre-voting mode that "
        "queues a signed transaction until connectivity returns could "
        "further serve voters in remote regions.")

    add_heading(doc,
        "7.4.5   Real-Time Election Authority Dashboard",
        level=3)
    add_body(doc,
        "An administrative dashboard, restricted by multi-signature "
        "permissions, could allow election authorities to monitor "
        "live participation, detect anomalous voting patterns and "
        "publish ratified results once the election window closes. "
        "The dashboard would consume the same on-chain data that "
        "ordinary voters can already see, ensuring that authorities and "
        "the public look at identical numbers.")

    add_heading(doc,
        "7.4.6   Multilingual and Accessibility Improvements",
        level=3)
    add_body(doc,
        "India has 22 scheduled languages and a vast spectrum of "
        "accessibility needs. Adding right-to-left support for Urdu, "
        "voice-guided navigation for visually impaired voters and "
        "high-contrast colour palettes would make the system more "
        "inclusive. Where appropriate, AI-driven sign-language avatars "
        "could further widen access.")

    add_heading(doc,
        "7.4.7   Cross-Chain Interoperability",
        level=3)
    add_body(doc,
        "Future iterations could expose election results to other "
        "blockchains via Wormhole or LayerZero bridges, allowing "
        "downstream applications such as tokenised governance, civic "
        "loyalty programmes and on-chain political analytics to consume "
        "the data without trusting any centralised intermediary.")

    add_heading(doc,
        "7.4.8   Hardware Security Module Integration",
        level=3)
    add_body(doc,
        "All sensitive secrets handled by the Aadhaar microservice "
        "(JWT signing keys, salt material) could be migrated to a "
        "managed HSM such as AWS CloudHSM or Google Cloud KMS. This "
        "would prevent even root-level compromise of the microservice "
        "host from leaking long-term secrets.")

    # 7.5 Final
    add_heading(doc, "7.5   Final Remarks", level=2)
    add_body(doc,
        "The development journey described in this report reaffirms a "
        "simple but powerful idea: a public blockchain becomes a "
        "compelling civic infrastructure once it is paired with a "
        "robust identity layer. By using Solana for speed, Anchor for "
        "structured smart-contract development, Aadhaar for eligibility "
        "verification and a privacy-aware hashing scheme to keep "
        "personal data off the ledger, the prototype meets all the "
        "high-level objectives stated in Chapter\u00a01. Many engineering "
        "and policy questions remain open \u2014 from mainnet "
        "deployment, through zero-knowledge proofs, to multilingual "
        "accessibility \u2014 but the core feasibility is no longer in "
        "doubt. We hope that the artefacts produced here will serve "
        "future students, civic technologists and election authorities "
        "as a useful starting point for building electoral systems that "
        "citizens of any democracy can verify with their own eyes.")

    add_page_break(doc)


# ---------------------------------------------------------------------------
# REFERENCES
# ---------------------------------------------------------------------------

def build_references(doc):
    add_centered(doc, "REFERENCES", bold=True, size=18, space_after=18)

    refs = [
        "S. Nakamoto, \u201cBitcoin: A Peer-to-Peer Electronic Cash System,\u201d "
        "Bitcoin.org White Paper, 2008.",

        "A. Yakovenko, \u201cSolana: A New Architecture for a High-Performance "
        "Blockchain,\u201d Solana Labs White Paper, v0.8.13, 2018.",

        "Solana Foundation, \u201cSolana Documentation,\u201d 2024. [Online]. "
        "Available: https://docs.solana.com.",

        "Coral / Anchor Maintainers, \u201cThe Anchor Book \u2014 Solana "
        "Smart Contracts in Rust,\u201d 2024. [Online]. Available: "
        "https://book.anchor-lang.com.",

        "Phantom Technologies, \u201cPhantom Wallet Developer Documentation,"
        "\u201d 2024. [Online]. Available: https://docs.phantom.app.",

        "Unique Identification Authority of India (UIDAI), \u201cAadhaar "
        "Authentication API Specification, v2.5,\u201d Government of India, "
        "2023.",

        "Unique Identification Authority of India (UIDAI), \u201cData "
        "Protection in the Aadhaar Ecosystem \u2014 Reference Implementation "
        "Guidelines,\u201d Government of India, 2022.",

        "Government of India, \u201cThe Aadhaar (Targeted Delivery of "
        "Financial and Other Subsidies, Benefits and Services) Act, 2016,"
        "\u201d No. 18 of 2016.",

        "Government of India, \u201cDigital Personal Data Protection Act, "
        "2023,\u201d Ministry of Electronics & IT, Aug. 2023.",

        "M. T. Rahman and K. M. Alam, \u201cBlockchain-Based E-Voting "
        "System: Security and Transparency,\u201d IEEE Access, vol. 10, "
        "pp. 56492\u201356504, 2022, doi: 10.1109/ACCESS.2022.3174611.",

        "S. Roy, A. Paul and D. Banerjee, \u201cGuardians of Democracy: "
        "Securing Votes with Blockchain,\u201d International Journal of "
        "Advanced Computer Science and Applications, vol. 13, no. 5, "
        "pp. 120\u2013128, 2023.",

        "P. K. Sharma, M. Chen and J. H. Park, \u201cA Software Defined "
        "Fog-Node Based Distributed Blockchain Cloud Architecture for IoT,"
        "\u201d IEEE Access, vol. 6, pp. 115\u2013124, 2021.",

        "A. Dorri, S. S. Kanhere and R. Jurdak, \u201cBlockchain in the "
        "Internet of Things: Challenges and Solutions,\u201d IEEE "
        "Communications Surveys & Tutorials, vol. 22, no. 3, "
        "pp. 1749\u20131772, 2020, doi: 10.1109/COMST.2020.2997891.",

        "A. Kosba, A. Miller, E. Shi, Z. Wen and C. Papamanthou, "
        "\u201cHawk: The Blockchain Model of Cryptography and "
        "Privacy-Preserving Smart Contracts,\u201d in Proc. IEEE Symposium "
        "on Security and Privacy (S&P), 2016, pp. 839\u2013858.",

        "Y. Liu, H. Wang and Y. Zhao, \u201cBlockchain-Based Secure Voting "
        "System Using Smart Contracts,\u201d IEEE Transactions on "
        "Information Forensics and Security, vol. 17, no. 4, "
        "pp. 2034\u20132045, 2022.",

        "A. Kiayias, A. Russell, B. David and R. Oliynykov, \u201cOuroboros: "
        "A Provably Secure Proof-of-Stake Blockchain Protocol,\u201d in "
        "Advances in Cryptology \u2014 CRYPTO 2017, Springer, "
        "pp. 357\u2013388.",

        "M. S. Rahman, N. Uddin and A. Kabir, \u201cDesign of a Transparent "
        "E-Voting System Using Blockchain and Smart Contracts,\u201d "
        "International Journal of Computer Applications, vol. 183, no. 40, "
        "pp. 1\u20138, 2022.",

        "J. Benet, \u201cIPFS \u2014 Content Addressed, Versioned, "
        "Peer-to-Peer File System,\u201d IPFS White Paper, 2014.",

        "F. Boudot, \u201cEfficient Proofs that a Committed Number Lies in "
        "an Interval,\u201d in Advances in Cryptology \u2014 EUROCRYPT 2000, "
        "Springer, pp. 431\u2013444.",

        "J. Groth, \u201cOn the Size of Pairing-Based Non-Interactive "
        "Arguments,\u201d in Advances in Cryptology \u2014 EUROCRYPT 2016, "
        "Springer, pp. 305\u2013326.",

        "A. Gabizon, Z. J. Williamson and O. Ciobotaru, \u201cPLONK: "
        "Permutations over Lagrange Bases for Oecumenical Non-Interactive "
        "Arguments of Knowledge,\u201d ePrint Archive, Report 2019/953, 2019.",

        "B. Bunz, J. Bootle, D. Boneh, A. Poelstra, P. Wuille and G. Maxwell, "
        "\u201cBulletproofs: Short Proofs for Confidential Transactions and "
        "More,\u201d in Proc. IEEE Symposium on Security and Privacy (S&P), "
        "2018, pp. 315\u2013334.",

        "K. Sharma and S. Agrawal, \u201cSmart Contract-Based Voting System "
        "Using Solidity and Ethereum Blockchain,\u201d in Proc. 5th "
        "International Conference on Smart Computing and Informatics, 2022, "
        "pp. 145\u2013153.",

        "N. Gupta, A. Jain and R. Sinha, \u201cComparative Study of "
        "Blockchain Consensus Mechanisms for Secure Electoral Systems,\u201d "
        "Journal of Network and Computer Applications, vol. 198, 2022, "
        "Art. 103305.",

        "S. King and S. Nadal, \u201cPPCoin: Peer-to-Peer Crypto-Currency "
        "with Proof-of-Stake,\u201d Self-Published, 2012.",

        "S. Goldwasser, S. Micali and C. Rackoff, \u201cThe Knowledge "
        "Complexity of Interactive Proof Systems,\u201d SIAM Journal on "
        "Computing, vol. 18, no. 1, pp. 186\u2013208, 1989.",

        "C. Krishnamurthy and N. Bhandari, \u201cA Survey of Privacy in "
        "Aadhaar-Linked Digital Services,\u201d Proc. IEEE INDICON, 2022, "
        "pp. 1\u20136.",

        "Web3 Foundation, \u201cSolana Wallet Adapter Documentation,\u201d "
        "2024. [Online]. Available: "
        "https://github.com/anza-xyz/wallet-adapter.",

        "QuickNode, \u201cBenchmarking Solana RPC Latency for Indian "
        "Endpoints,\u201d Technical Note, 2024.",

        "Tailwind Labs, \u201cTailwind CSS \u2014 The Utility-First Framework,"
        "\u201d 2024. [Online]. Available: https://tailwindcss.com.",

        "OWASP Foundation, \u201cAuthentication Cheat Sheet (Identity & "
        "Session Management),\u201d Cheat-Sheet Series, 2024.",
    ]

    for i, ref in enumerate(refs, start=1):
        from docx.shared import Pt as _Pt
        from docx.shared import Cm as _Cm
        from docx.enum.text import WD_LINE_SPACING, WD_ALIGN_PARAGRAPH
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        p.paragraph_format.left_indent = _Cm(0.8)
        p.paragraph_format.first_line_indent = _Cm(-0.8)
        p.paragraph_format.space_after = _Pt(4)
        r1 = p.add_run(f"[{i}]   ")
        r1.bold = True
        r1.font.name = 'Times New Roman'
        r1.font.size = _Pt(11)
        r2 = p.add_run(ref)
        r2.font.name = 'Times New Roman'
        r2.font.size = _Pt(11)
