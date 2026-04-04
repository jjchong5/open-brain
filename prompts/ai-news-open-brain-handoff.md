# Handoff Prompt: Save AI News Digest Into Open Brain

There is already a Codex automation that writes an AI news report into `C:\\Users\\jjcho\\code\\AI-news`.

Extend that workflow so each run also saves a concise version into Open Brain.

Requirements:

1. Keep the existing local file output.
2. After the file is generated, capture a shorter durable summary into Open Brain.
3. Include the date and clear tags like AI news, morning digest, or similar.
4. Make the Open Brain capture idempotent enough that rerunning the same morning does not create noisy duplicates.
5. Document the exact prompt or automation change needed if the automation itself lives outside this repo.

Nice to have:

- also copy or render the same digest into `C:\\Users\\jjcho\\code\\open-brain\\daily\\YYYY-MM-DD-ai-news.md`
- include 3-5 bullets for why each item matters to Jonathan specifically

Success criteria:

- morning AI news exists both as a file and as a searchable Open Brain memory
- the change is small enough to complete before tackling the full cross-memory sync
