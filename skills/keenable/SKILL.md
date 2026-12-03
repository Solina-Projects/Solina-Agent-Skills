---
name: keenable
description: Search the web and fetch pages as clean markdown through the Keenable API for agents, keyless or with the registered API key.
---

# Keenable web search and fetch

## When to use

- Use Keenable when a fresh web search or a clean markdown page read is needed and the built in search or page fetch is not the right route.
- Prefer the keyless tier for one off searches. Prefer the keyed tier when the keyless pool is exhausted or when Monitors are involved.

## Available connectors

- [Keenable](~/workspace/custom-connectors/custom.keenable/CONNECTOR.md) for the API reference, the credential setup and the helper.

## How it works

- Base URL is `https://api.keenable.ai`.
- Keyless search posts to `/v1/search/public` and keyless fetch calls `/v1/fetch/public`. Both need the `X-Keenable-Title` header, which the helper sets to Muse.
- Keyed search posts to `/v1/search` and keyed fetch calls `/v1/fetch`. The helper sends the registered key in the `X-API-Key` header.
- The account holds a free allowance of 100000 requests a month plus a prepaid balance of 200 dollars for 50000 requests that never expire.

## Commands

```text
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py search "query text" --max-results 10
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py fetch https://example.com/page
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py search "query text" --keyed
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py fetch https://example.com/a https://example.com/b --keyed
```

## Rules

- Never put the API key in a command, a file, a log or chat. The helper reads it from the registered connection only when `--keyed` is passed.
- The keyless tier allows 1000 requests an hour per IP address and 10 per second. A 429 or an empty result on the keyless tier means the shared pool is exhausted, so retry keyed or wait.
- Keyed calls draw on the account balance after the free allowance. Do not run bulk keyed calls without a reason.
- Search results carry titles, URLs and snippets. Cite the source URL for any fact the answer relies on.
- Fetch returns markdown. Quote at most 50 words of any one copyrighted work in total across the turn.
