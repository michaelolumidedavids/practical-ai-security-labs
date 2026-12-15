# Residual risk statement: Travel Assistant Agents

- **System and date:** Travel Assistant Agents, threat model review of [date].
- **Highest remaining risk after Required controls:** an injected instruction in a hotel page could still mislead the Booking agent's *recommendations* (wrong hotel suggested). Rated Medium: it cannot trigger payment or email without the traveller confirming the exact action.
- **Accepted by:** [product owner name], who accepts misleading recommendations at Medium until content filtering for web pages is evaluated.
- **Not accepted:** any unconfirmed payment or email to a new address. Both are blocked in the tools themselves.
- **Next review:** before any new tool or MCP server is added, and no later than three months from the date above.
