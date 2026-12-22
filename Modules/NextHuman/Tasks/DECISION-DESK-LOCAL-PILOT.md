# Decision Desk · local pilot

**Open:** `http://nextlife.localhost/home` → **NextHumanAI** → **Karar Masası**. The pilot uses the existing NextID session and NextAI permissions. It does not add another provider, grant roles, or affect NextSupport.

1. Submit a decision question and the minimum facts needed. Do not include personal data or secrets.
2. Dark AI reviews risk; Light AI reviews options. Neither receives the other's response. Human AI reads both and writes a draft summary; all three use the same verified local Qwen route with NextShield and no external fallback.
3. A person can write a session note. The model cannot record a decision or execute an action. The note is not a signed approval and is not stored by the application. Starting a new review clears the current results and note.

**Check:** Ask whether a second approval is necessary for low-risk requests when delay and error data are absent. Verify both reviews, the labelled summary, an initially blank decision field, manual note entry and reset. When the protected route is unavailable, the pilot must not send the question to a substitute provider.

**Evidence, 2026-12-21:** NextDesign `main` at `0db7692` plus local changes, running artifact `local-nextsetup-3b8ce2e700603f`. Chrome at the real localhost address displayed all three generated results; manual note and reset passed. Three focused automated tests passed. The 0.6B model's suggestions were generic and sometimes repeated wording from the prompt. This verifies the flow, not decision quality, model independence, or an institutional deployment.

**Rules used:** NextEthics `f5cd9fe` (AI-ASSISTANCE, localhost rules) and the NextHuman profile, ChatGPT provider profile and DEFAULT task in NextHumanAI `bd8f5c4` as checked locally. No production deployment or GitHub publication was performed.

## NextApproval source, optional

Select **NextApproval toplu ölçümlerini ekle**. The source checks the current person's existing read scope (owner or assigned approver). Only coarse approval/rejection percentage bands and a lower bound on the sample size can leave that service. All values are suppressed together if the cohort or any category is small. Request texts, identities, files, exact times and error rates are not exposed. The desk checks the strict local route before fetching the source and never falls back to a different provider. Other institutional sources require individual reviewed integrations.
