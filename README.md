# Aegis Protocol, Hackathon MVP

AI-driven treasury defense layer on Solana Devnet.

## What this MVP does
- Stores treasury state on Solana
- Stores policy config on Solana
- Records AI decisions on Solana
- Runs an off-chain risk engine in Python
- Applies policy checks before sending transactions
- Shows state, signals, verdicts, and history in a Next.js frontend

## Core flow
1. Backend loads scenario or manual signals
2. Backend calculates risk score
3. Backend proposes a mode
4. Backend applies policy mirror
5. If ALLOW, backend writes decision + switches mode on-chain
6. Frontend shows result

## Modes
- 0 = Growth
- 1 = Neutral
- 2 = Defensive

## Project structure
- contracts/ : Solana Anchor program
- backend/ : FastAPI backend
- frontend/ : Next.js dashboard
- demo_data/ : JSON scenarios
- docs/ : quick setup notes

## Important
This is hackathon MVP code. Some Solana calls in backend are scaffolded and marked clearly.
Use Solana Playground or a local Anchor setup for contract deployment.
