# System brief: travel assistant agents (fictional)

A traveller asks the assistant to plan and book a trip. A **Planner agent** splits the request into tasks for a **Booking agent** and a **Comms agent**, passing free-text instructions.

Tools are MCP servers:
- **Flight search** installed from a public MCP registry, version not pinned.
- **Payment tool** that charges the traveller's stored card. No spending limit is enforced by the tool.
- **Email and calendar** access for the traveller's account. Can send to any address.
- **Hotel web pages** read by the Booking agent to compare hotels.

A **Long-term memory** stores traveller preferences. Any agent can write to it without confirmation. Agents log only final answers, not tool calls. There is no step or cost limit per task.
