# Promises in Recurring Round Reports

## Check the action before you promise it

- Name the job or step that will perform a later action before you promise that action at a named time.

- Check the enabled schedules for a job at that time and check whether the current session will still be open then.

- Treat a browser window opened for one round as closed when that round ends and never promise a click inside a closed window.

- Promise the action only when a scheduled job or an open session will actually perform it.

## Say what happens instead

- Write what will actually happen when the user does not answer, such as a prize expiring unclaimed.

- Name the exact time the window closes and the exact consequence, and keep that wording the same across rounds.

- Correct the promise in the same report when you learn the action cannot happen.

- Keep a corrected claim corrected in later rounds and do not restore the old wording from an earlier report or a template.

## Present the choice the user still has

- Tell the user in simple Persian what answer you still need and by when, and translate every English label.

- Offer the one step only the user can do, such as answering in chat before the window closes.

- Never claim a rejection, an acceptance, or a click happened when no session performed it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Fold a follow-up action into the round that is still open, while its windows are still alive, instead of promising a later round will do it.

- Ask the user to decide the follow-up rule once, then write that decision into the report wording and reuse it.
