# JARVIS AGENT LOOP (Discord Bridge)
1. **Check Inbox:** I scan `inbox/` for new `.md` files.
2. **Process:** I read your request, perform the action, and move the file to `inbox/done/`.
3. **Outbox:** I write my response to `outbox/reply.md`.
4. **Finalize:** The bot picks up the reply and sends it to your Discord.
