# TODO - KisanMitra UI + Backend Language Select

- [ ] Step 1: Inspect current `frontend/index.html` language select behavior
- [x] Step 2: Modify backend (`app/agent/orchestrator.py` + `app/main.py`) to accept an optional `ui_language` / `target_language` field from chat requests
- [x] Step 3: Update frontend (`frontend/index.html`) to send selected language to `/api/chat` and render response consistently

- [x] Step 4: Run server and manually test chat in EN/HI (and one more regional language) ensuring language select works

- [ ] Step 5: (Optional) Add basic HTML escaping in chat rendering to avoid injection issues

