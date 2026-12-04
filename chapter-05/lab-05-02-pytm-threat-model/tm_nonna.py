#!/usr/bin/env python3
"""Lab 5.2: threat model as code for the "Ask Nonna" recipe assistant.

    python tm_nonna.py --dfd | dot -Tpng -o nonna_dfd.png    # draw the DFD
    python tm_nonna.py --report report_template.md > threats.md
    python tm_nonna.py --list                                  # every rule pytm knows
"""
from pytm import TM, LLM, Actor, Agent, Boundary, Dataflow, Datastore, Process, Server

tm = TM("Ask Nonna recipe assistant")
tm.description = ("A web chatbot that answers cooking questions. It searches a "
                  "recipe library (RAG), can read web pages users paste, and can "
                  "email a shopping list to the user.")
tm.assumptions = ["The LLM runs on our own server (Ollama), not a cloud API.",
                  "Users must sign in before chatting."]
tm.isOrdered = True

internet = Boundary("Internet")
app_zone = Boundary("Application zone")
ai_zone = Boundary("AI zone")

user = Actor("User")
user.inBoundary = internet

web = Server("Chat web app")
web.inBoundary = app_zone
web.controls.sanitizesInput = False      # change these to see threats appear or vanish
web.controls.encodesOutput = False

agent = Agent("Nonna agent")
agent.inBoundary = ai_zone
agent.usesExternalTools = True           # web fetch and email tools
agent.validatesToolLaunchConfig = False

model = LLM("llama3.2 model")
model.inBoundary = ai_zone
model.isThirdParty = False
model.isSelfHosted = True
model.processesUntrustedInput = True
model.hasRAG = True
model.hasSystemPrompt = True
model.hasContentFiltering = False
model.hasAgentCapabilities = True
model.hasAccessToSensitiveSystems = True   # it can send email
model.processesPersonalData = True         # users type names and diets
model.controls.implementsPOLP = False

vectors = Datastore("Recipe vector store")
vectors.inBoundary = ai_zone

mailer = Process("Email service")
mailer.inBoundary = app_zone

# Note: pytm 1.4.1 crashes in --report mode when flows carry pytm Data
# objects, so this lab describes the data in the flow names instead.
for name, src, dst, proto in [
    ("User question", user, web, "HTTPS"),
    ("Prompt to agent", web, agent, "HTTP"),
    ("Search recipes", agent, vectors, "HTTP"),
    ("Recipe chunks", vectors, agent, "HTTP"),
    ("Prompt plus context", agent, model, "HTTP"),
    ("Model answer", model, agent, "HTTP"),
    ("Send shopping list", agent, mailer, "SMTP"),
    ("Answer to user", web, user, "HTTPS"),
]:
    flow = Dataflow(src, dst, name)
    flow.protocol = proto

if __name__ == "__main__":
    tm.process()
