# Aadhaar-Verified Voting DApp on Solana

This repository contains a **Solana Anchor program** plus a **Next.js** frontend that binds one wallet per verified Aadhaar identity (demo flow) and runs on-chain voting for proposals. Optional **Python** scripts generate a formal project report (DOCX) for documentation or coursework.

## Repository layout

| Path | Purpose |
|------|---------|
| [`voting-dapp/`](voting-dapp/) | Anchor workspace: Rust program, tests, migrations |
| [`voting-dapp/app/`](voting-dapp/app/) | Next.js 15 frontend (wallet, verify, proposals) |
| [`build_scripts/`](build_scripts/) | Generates *Aadhaar-Verified Decentralised Voting DApp on Solana — Project Report.docx* |

## Voting DApp — prerequisites

- [Rust](https://rustup.rs/), [Solana CLI](https://docs.solana.com/cli/install-solana-cli-tools), [Anchor](https://www.anchor-lang.com/docs/installation) (aligned with `@coral-xyz/anchor` **0.32.x** in this project)
- Node.js and npm (or yarn) for the Anchor TS toolchain and the web app
- A Solana wallet (e.g. Phantom) configured for **Devnet**

The program ID and devnet deployment in this repo are configured in [`voting-dapp/Anchor.toml`](voting-dapp/Anchor.toml) (`voting_dapp`).

## Voting DApp — run the frontend

From the app directory:

```bash
cd voting-dapp/app
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000), connect Phantom on **Devnet**, then use **/verify** to link the demo identity before voting on **/proposals**.

Optional RPC override:

```bash
set NEXT_PUBLIC_SOLANA_RPC_URL=https://api.devnet.solana.com
npm run dev
```

More detail (identity flow, demo OTP, security notes) is in [`voting-dapp/app/README.md`](voting-dapp/app/README.md).

## Voting DApp — Anchor workspace (from `voting-dapp/`)

Typical workflow after installing dependencies at the workspace root (`npm install` or `yarn` in `voting-dapp/`):

```bash
cd voting-dapp
anchor build
anchor test
```

Deploy or migrate using your own wallet and cluster as needed; see [Anchor deployments](https://www.anchor-lang.com/docs/cli#anchor-deploy). If you deploy a new program, update the program ID in the program source, `Anchor.toml`, and the frontend IDL as required.

## Project report (DOCX)

The `build_scripts` package assembles a long-form Word document. From the repository root:

```bash
cd build_scripts
pip install python-docx
python main.py
```

Output is written next to the script run (see `main.py` for the exact filename). Requires [python-docx](https://python-docx.readthedocs.io/).

## License and disclaimer

The **Aadhaar verification** path is a **demo** (mock OTP, client-side hashing). It is **not** UIDAI/DigiLocker production KYC. Do not ship this flow as real identity verification without a compliant KYC provider and a reviewed security model. See the frontend README for caveats.

The program declares **ISC** in [`voting-dapp/package.json`](voting-dapp/package.json); other components may use their own licenses per package metadata.
