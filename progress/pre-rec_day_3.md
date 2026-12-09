# Pre-requisites for Day 3

- **Project:** ElevateVoice AI
- **Prepared:** 09 December 2026
- **Purpose:** Finish the remaining Day 1 and Day 2 checklist items in a clear order before starting Day 3.

Use this document with the [Day 1 log](./day_1.md) and [Day 2 log](./day_2.md). This is a work plan, not evidence that the tasks below are already complete.

## Current status

- **Day 1:** The FastAPI foundation is in place. The `.env.example` file is absent; Docker Compose, PostgreSQL, Redis, Pipecat pipeline verification, and WhatsApp preparation remain.
- **Day 2:** The static Twilio outbound-call flow is recorded as successful, but was not re-tested during the documentation review. The latest available Gemini test record returned `API_KEY_INVALID`. Twilio Media Streams and the end-to-end audio echo are still pending.
- **Environment:** `.venv313` is Python 3.13.2 and has Pipecat, Google GenAI, and Twilio installed. The current `requirements.txt` does not yet declare every dependency used by that environment, including `pipecat-ai` and `python-dotenv`.

## Rules for completing this plan

- Use `.venv313` for the voice-agent work and verify the interpreter before installing or running packages.
- Keep credentials in the ignored local `.env`. Put only empty values or safe placeholders in `.env.example`; never commit API keys, auth tokens, real phone numbers, or temporary tunnel URLs.
- Use only verified test destinations and obtain the recipient's consent before placing calls or sending messages. Live provider tests may incur charges.
- Update the Day 1 and Day 2 logs only after each item has observable evidence. A package being installed is not proof that its integration works.
- Keep the Day 2 scope aligned with its current Definition of Done: a working Twilio audio echo. A complete autonomous STT/LLM/TTS phone conversation is not required for this gate and should be treated as Day 3 scope unless explicitly added.

## Ordered completion plan

### 0. Make the workspace reproducible

- [ ] Confirm `.venv313` runs Python 3.13.2 and activate it for all following commands.
- [ ] Reconcile `requirements.txt` with the project: include the direct runtime dependencies used by the app, including `pipecat-ai` and `python-dotenv`; use the Uvicorn WebSocket-capable extra if needed. Add audio libraries only when selected by the implementation.
- [ ] Install from the updated manifest in `.venv313`, then run `python -m pip check`.
- [ ] Create the missing root `.env.example` with placeholders for Gemini, Twilio, database, Redis, and any selected Meta/WhatsApp settings. Add corresponding `Settings` fields where needed. Do not copy values from `.env`.
- [ ] Confirm `.env` and virtual environments are ignored by Git. Check that the intended `__init__.py` package files are present and tracked; add them if the package layout requires them.
- [ ] Run a local import/startup smoke test before proceeding.

**Gate:** A fresh environment can install the declared dependencies, application imports work, and no secret is staged.

### 1. Finish Day 1 infrastructure

1. **Add Docker Compose configuration**
   - Create `docker-compose.yml` for PostgreSQL and Redis.
   - Configure persistent database storage, health checks, and local development ports.
   - Keep credentials out of the compose file; load them from local environment configuration.
   - Validate the file with `docker compose config`.
2. **Start and verify PostgreSQL**
   - Start the service and wait for its health check.
   - Set `DATABASE_URL` locally and verify that the application can connect and execute a minimal query.
3. **Start and verify Redis**
   - Start the service and wait for its health check.
   - Set `REDIS_URL` locally and verify a basic set/get round trip.
4. **Record the results**
   - Note the exact commands and pass/fail results in the Day 1 log, without including passwords or connection strings containing credentials.

**Gate:** Both services are healthy, reachable from the application environment, and restart without losing expected database data.

### 2. Complete Day 1 integration preparation

1. **Prepare the telephony configuration**
   - Confirm Twilio credentials, the configured caller ID, account status, and the trial account's verified-destination restrictions.
   - Re-run the account-connection check without printing credentials.
   - Confirm the intended demonstration destination is permitted before any live call.
2. **Prepare WhatsApp Business**
   - Confirm access to the Meta Developer app and WhatsApp Business Platform/test sender.
   - Record the sender, webhook, token, template-approval, and business-verification requirements.
   - Document consent and opt-out handling before sending any message.
   - Treat provider approval or account access as an explicit blocker; do not mark this item complete while it is pending.
3. **Verify the backend foundation**
   - Start FastAPI and check `/`, `/health`, `/api/v1/status`, Swagger, and `/api/v1/voice/status`.
   - Confirm the voice status endpoint is understood as a placeholder until the Pipecat pipeline is actually wired in.

### 3. Verify Gemini before using it in the pipeline

- [ ] Replace the rejected local Gemini key with a valid key; never paste it into chat, source code, logs, or this file.
- [ ] Run `python test_gemini.py` from the project root using `.venv313`.
- [ ] Confirm the request using `gemini-3.5-flash-lite` returns a non-empty response. The model ID is documented by Google, but account access must be proven by this test.
- [ ] Record only the model ID, success/failure, and safe error summary in the Day 2 log.

**Gate:** Authentication and one model response succeed. If this remains blocked, stop the dependent Gemini/Pipecat work and record the blocker; do not mark Day 2 complete. This step also satisfies the Gemini authentication item in the Day 2 checklist.

### 4. Complete the Pipecat foundation and close Day 1

- [ ] Declare Pipecat and the selected service dependencies in `requirements.txt`.
- [ ] Build and run a minimal, testable Pipecat pipeline with its chosen transport and audio input/output.
- [ ] Select and verify the STT and TTS providers; keep their credentials local.
- [ ] Connect the Gemini-backed LLM service using the successful check above. If a provider is unavailable, record the blocker rather than reporting a successful integration.
- [ ] Keep this pipeline smoke test separate from the Twilio Media Streams echo implementation below.
- [ ] Re-run the API smoke checks above and confirm the voice status endpoint reflects the pipeline only after it is wired in.

**Day 1 is complete when:** the missing template and package tracking are fixed; Docker, PostgreSQL, and Redis pass their checks; Pipecat's minimal pipeline is verified; Twilio and WhatsApp preparation meets the documented scope; and the Day 1 checklist has no unchecked items.

### 5. Prepare the Twilio public webhook configuration

- [ ] Replace the temporary hard-coded Ngrok URL in `app/api/routes.py` with a configured public base URL loaded from settings.
- [ ] Add an empty placeholder for that setting to `.env.example`; keep the live tunnel URL only in local `.env`.
- [ ] Confirm the FastAPI server and tunnel expose HTTPS for webhooks and WSS for Media Streams.
- [ ] Verify the existing health and TwiML endpoints through the current tunnel before changing the call flow.

**Gate:** The webhook URL is configurable, reachable, and contains no expired or copied tunnel hostname in committed files.

### 6. Implement and verify Twilio Media Streams

1. **Add the bidirectional WebSocket endpoint**
   - Add `/api/v1/voice/stream` and update TwiML to connect to its `wss://` URL using `<Connect><Stream>`.
   - Keep the existing static welcome flow available until the WebSocket path has passed its smoke test.
2. **Handle the stream lifecycle**
   - Accept the connection and parse Twilio `connected`, `start`, `media`, and `stop` events.
   - Track the stream identifier, decode Base64 media payloads, handle disconnects, and report malformed events explicitly.
   - Validate Twilio requests/signatures where applicable; do not accept arbitrary public streams as trusted calls.
3. **Verify audio format handling**
   - Confirm inbound audio is mono, 8 kHz `audio/x-mulaw`.
   - Decode to PCM and resample to 16 kHz if required by the selected Pipecat/STT path.
   - Before sending audio back, convert it to Twilio's expected 8 kHz μ-law format and Base64-encode it. Do not send a WAV file/header as a media payload.
4. **Implement echo**
   - Return the received audio in correctly sequenced Twilio media messages.
   - Handle stream stop and socket closure cleanly; log call/stream identifiers without logging audio or credentials.
5. **Test in layers**
   - First test the WebSocket event handling without placing a call.
   - Then test the Twilio connection and media frames using an authorized, verified test destination.
   - Finally confirm the caller hears their spoken audio echoed back, with no one-way audio or format errors.

**Gate:** Twilio connects over WSS, FastAPI receives media, conversion round-trips correctly, outbound media is accepted, and a real end-to-end echo test passes.

### 7. Close the Day 2 checklist

- [ ] Gemini key authentication and model response pass.
- [ ] Twilio account connection and existing static welcome call remain functional.
- [ ] The public URL is configurable and the TwiML webhook is reachable.
- [ ] The Media Streams WebSocket connects and processes the expected lifecycle events.
- [ ] Inbound/outbound audio format conversion is verified.
- [ ] An authorized live call completes the two-way echo test.
- [ ] Update the Day 2 log with verified results; remove no evidence of failures, and do not claim a full AI conversation unless STT, LLM, and TTS are actually connected end to end.

## Day 3 entry gate

Start Day 3 only after:

- The Day 1 checklist is fully complete with evidence for each item.
- The Day 2 checklist is fully complete, including Gemini API success and the live Twilio echo test.
- No required provider access or approvals remain blocked.
- `.env.example` contains placeholders only, no secrets or personal numbers are in tracked files, and `git diff --check` passes.
- The Day 1 and Day 2 logs match the verified state and the completed work has been pushed.

**Completing this context document does not itself complete Day 1 or Day 2.** This file records the sequence and acceptance checks; execute the checklist before declaring those days 100% complete.

## References

- [Pipecat installation requirements](https://docs.pipecat.ai/pipecat/get-started/introduction)
- [Gemini 3.5 Flash-Lite model documentation](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite)
- [Twilio trial account restrictions](https://www.twilio.com/docs/usage/trials)
- [Twilio Media Streams WebSocket messages](https://www.twilio.com/docs/voice/media-streams/websocket-messages)