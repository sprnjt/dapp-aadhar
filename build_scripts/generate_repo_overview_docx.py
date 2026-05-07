# -*- coding: utf-8 -*-
"""
Generates REPOSITORY_TECHNICAL_OVERVIEW.docx — a detailed, reader-friendly
description of what is implemented in the FINAL-YEAR workspace (voting dapp,
.Anchor program, frontend, tests, report tooling).

Run from anywhere:
  python generate_repo_overview_docx.py

Requires: python-docx (same as build_report.py).
"""

from pathlib import Path

from build_report import (
    add_body,
    add_bullet,
    add_centered,
    add_code_block,
    add_heading,
    add_table,
    make_document,
)


def main():
    root = Path(__file__).resolve().parent.parent
    out_path = root / "REPOSITORY_TECHNICAL_OVERVIEW.docx"

    doc = make_document()
    add_centered(
        doc,
        "TECHNICAL OVERVIEW — WHAT IS IN THIS REPOSITORY",
        bold=True,
        size=18,
        space_after=6,
    )
    add_centered(
        doc,
        "Aadhaar-aware decentralised voting on Solana — code, tests, and tooling",
        italic=True,
        size=12,
        space_after=14,
    )

    add_heading(doc, "1. Purpose of this document", level=2)
    add_body(
        doc,
        "This document explains what has been built and where to find it. It is "
        "written for supervisors, teammates, or future maintainers who may not be "
        "familiar with Anchor or Solana. The project is an academic / prototype "
        "system: it demonstrates on-chain voting, identity binding via a hashed "
        "Aadhaar number, and a web client. It is not a production government "
        "e-voting deployment."
    )

    add_heading(doc, "2. What the system does (in plain language)", level=2)
    add_body(
        doc,
        "Users connect a cryptocurrency wallet (typically Phantom) on Solana devnet. "
        "They enter a twelve-digit Aadhaar number and a mock one-time password. "
        "The application hashes the number and records on the blockchain that this "
        "hash is linked to exactly one wallet. For each voting proposal, each "
        "wallet may cast one vote while the proposal is open. Vote counts are stored "
        "on-chain. The same Aadhaar hash cannot be registered to a second wallet, "
        "which limits one person from registering many wallets under the same demo "
        "identity."
    )

    add_heading(doc, "3. Repository layout", level=2)
    add_table(
        doc,
        ["Path", "Description"],
        [
            [
                "voting-dapp/",
                "Anchor workspace: Rust program, TypeScript tests, root Node deps.",
            ],
            [
                "voting-dapp/programs/voting-dapp/src/lib.rs",
                "On-chain voting program (instructions, accounts, errors).",
            ],
            [
                "voting-dapp/app/",
                "Next.js frontend: pages, components, IDL, Solana wallet integration.",
            ],
            [
                "voting-dapp/tests/voting-dapp.ts",
                "Integration tests for registration, voting, and error cases.",
            ],
            [
                "build_scripts/",
                "Python pipeline that builds the formal academic DOCX report.",
            ],
            [
                "VOTING.JS",
                "Optional Node script (docx npm package) for document generation.",
            ],
            [
                "PROJECT_WHAT_IS_DONE.md",
                "Markdown counterpart of this overview (easier diff in Git).",
            ],
        ],
        caption="Main folders and files",
        widths=[1.55, 3.95],
    )

    add_heading(doc, "4. On-chain program (Solana / Anchor)", level=2)
    add_body(
        doc,
        "The program is written in Rust with the Anchor framework. State is stored "
        "in accounts; many addresses are Program Derived Addresses (PDAs): "
        "deterministic addresses derived from seeds and the program id, without "
        "separate keypairs.",
    )
    add_heading(doc, "4.1 Account types", level=3)
    add_bullet(doc, bold_lead="ProgramState:", text="Stores proposal counter and authority set at initialise.")
    add_bullet(doc, bold_lead="VoterRegistry:", text="Maps a thirty-two-byte Aadhaar hash to one wallet and a registration time.")
    add_bullet(doc, bold_lead="Proposal:", text="Title, description, creator, yes/no counts, voting window (unix timestamps), active flag, voter count.")
    add_bullet(doc, bold_lead="VoterInfo:", text="Per proposal and voter: whether they voted and their yes/no choice.")

    add_heading(doc, "4.2 PDA seeds (how addresses are found)", level=3)
    add_table(
        doc,
        ["Account", "Seeds (conceptual)"],
        [
            ["Program state", '[\"program_state\"]'],
            ["Voter registry", '[\"voter_id\", thirty_two_byte_hash]'],
            ["Proposal index i", '[\"proposal\", i as eight little-endian bytes]'],
            ["Ballot record", '[\"voter\", proposal_pubkey, voter_pubkey]'],
        ],
        caption=None,
        widths=[2.4, 3.1],
    )

    add_heading(doc, "4.3 Instructions", level=3)
    add_body(doc, "The following operations can be invoked as transactions:")
    add_bullet(doc, bold_lead="initialize —", text="Creates ProgramState; sets proposal count to zero and records the authority.")
    add_bullet(doc, bold_lead="register_voter —", text="Creates a VoterRegistry for the given hash; fails if that hash is already registered (prevents two wallets for the same hash).")
    add_bullet(doc, bold_lead="create_proposal —", text="Creates a new proposal with a title, description, and start/end times; requires end after start.")
    add_bullet(doc, bold_lead="cast_vote —", text="During the open window, records one vote per wallet per proposal; requires the voter registry account to belong to the signing wallet (stops using someone else's identity); rejects duplicate votes.")
    add_bullet(doc, bold_lead="finalize_proposal —", text="Marks the proposal inactive; may be called after the end time or early by the proposal creator in the current logic.")

    add_heading(doc, "4.4 Events and errors", level=3)
    add_body(
        doc,
        "The program emits events (for example proposal created, vote cast, voter "
        "registered) for explorers and indexing. Errors include inactive proposal, "
        "voting window violations, already voted, and Aadhaar mismatch between "
        "registry and signer."
    )

    add_heading(doc, "5. Web application (Next.js)", level=2)
    add_body(
        doc,
        "The frontend lives under voting-dapp/app. It uses Next.js, React, Tailwind CSS, "
        "Framer Motion, the Solana wallet adapter (Phantom, Solflare, Torus), and Anchor "
        "client code against a JSON Interface Definition File (IDL) bundled in the repo."
    )
    add_heading(doc, "5.1 Major routes", level=3)
    add_bullet(doc, bold_lead="/ —", text="Landing page with navigation to proposals.")
    add_bullet(doc, bold_lead="/verify —", text="Collects Aadhaar and mock OTP, hashes locally, registers on-chain when allowed.")
    add_bullet(doc, bold_lead="/proposals —", text="Lists proposals; create modal; voting and finalisation; checks wallet is linked to a verified registry.")
    add_bullet(doc, bold_lead="/docs and /about —", text="Static help and about pages.")

    add_heading(doc, "5.2 Identity handling (demo)", level=3)
    add_body(
        doc,
        "The literal Aadhaar number is hashed in the browser with SHA-256 over a salted "
        "string (salt label voting-dapp-v1). Only the thirty-two-byte hash is stored "
        "on-chain. The mock OTP is fixed (123456). A short session record (hash hex and "
        "wallet) may be cached in browser localStorage for convenience; the blockchain "
        "registry remains authoritative."
    )

    add_heading(doc, "5.3 Program id caution", level=3)
    add_body(
        doc,
        "The Rust declare_id string and Anchor.toml may not match the program address "
        "embedded in app/idl/voting_program.json and the frontend PROGRAM_ID constant. "
        "Anyone deploying a fresh build must regenerate the IDL and update every client "
        "reference so transactions hit the deployed program.",
    )

    add_heading(doc, "6. Automated tests", level=2)
    add_body(
        doc,
        "File: voting-dapp/tests/voting-dapp.ts. Tests run via anchor test (ts-mocha). "
        "They cover successful registration, rejection of a second wallet for the same "
        "hash, voting, double-vote rejection, voting before start time, invalid proposal "
        "windows, and voting with a registry that does not match the signer."
    )

    add_heading(doc, "7. Academic report tooling", level=2)
    add_body(
        doc,
        "The build_scripts folder contains Python modules that assemble a full project "
        "report as a Word file (title page, chapters, references). Entry point: main.py. "
        "The root file VOTING.JS is an alternative JavaScript-based document builder."
    )

    add_heading(doc, "8. How to run (summary)", level=2)
    add_body(doc, "Anchor program (from voting-dapp directory):")
    add_code_block(
        doc,
        "npm install\nanchor build\nanchor deploy\nanchor test",
        caption=None,
    )
    add_body(doc, "Frontend (from voting-dapp/app directory):")
    add_code_block(
        doc,
        "npm install\nnpm run dev",
        caption=None,
    )
    add_body(
        doc,
        "Use Solana devnet, fund the wallet with devnet SOL, and set the wallet to "
        "devnet in Phantom. Optional environment variable NEXT_PUBLIC_SOLANA_RPC_URL "
        "can point to a custom RPC endpoint."
    )

    add_heading(doc, "9. Security and privacy (non-production)", level=2)
    add_body(
        doc,
        "There is no real UIDAI or bank-grade KYC. The hash with a public salt is not "
        "suitable for high-assurance identity against motivated attackers. Lost wallets "
        "cannot re-bind the same hash with the current instruction set. See "
        "voting-dapp/app/README.md for a fuller list of caveats before reusing this code."
    )

    add_heading(doc, "10. Where to read more in the repo", level=2)
    add_bullet(doc, bold_lead="On-chain logic:", text="voting-dapp/programs/voting-dapp/src/lib.rs")
    add_bullet(doc, bold_lead="Frontend README:", text="voting-dapp/app/README.md")
    add_bullet(doc, bold_lead="Markdown overview:", text="PROJECT_WHAT_IS_DONE.md (more detail and tables)")

    doc.save(str(out_path))
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
