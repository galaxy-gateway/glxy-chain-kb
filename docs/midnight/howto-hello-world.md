# How to deploy a hello-world contract with mnkit

As of 2026-12-30.

Follow the official guide for the full contract text and tests: [Create your first Midnight contract](https://docs.midnight.network/getting-started/hello-world). This page is the command path.

## Prerequisites

- Linux or macOS. On Windows, use WSL.
- Node.js 22 or later.
- Docker with Compose v2, running.

mnkit installs the Compact compiler on first compile if it is missing.

## Local path

```bash
npx mnkit init hello-world
cd hello-world
```

Edit `contract/hello-world.compact`. The official example stores a disclosed string on a public ledger field.

```bash
npm run compile:fast
npx mnkit derive
npm run typecheck && npm run test:sim
npm run validate
```

`validate` compiles, starts a local node, indexer, and proof server, waits for the local wallet to have DUST, deploys, runs tests, and stops the local network.

To deploy locally without the full test loop:

```bash
npm run env:up
npm run wait:dust
npx mnkit deploy
```

The local deployment record is written under the project's deployments folder. Do not commit wallet seeds or private-state passwords.

## Preview or Preprod

1. Start a local proof server: `npm run proof:up`.
2. Fund a wallet on that network and register tNIGHT for DUST.
3. Put the wallet secret and `MIDNIGHT_PRIVATE_STATE_PASSWORD` in a local env file that git ignores. Never commit that file.
4. Deploy:

```bash
npx mnkit deploy --network preview
```

Use `--network preprod` for Preprod. mnkit does not deploy to Mainnet.

Sources: [Create your first Midnight contract](https://docs.midnight.network/getting-started/hello-world), [Quickstart](https://docs.midnight.network/getting-started/quickstart), [Networks and environments](https://docs.midnight.network/guides/networks-and-environments).
