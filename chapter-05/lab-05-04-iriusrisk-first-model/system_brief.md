# System brief: SkyHarbor Airways support chatbot (fictional)

SkyHarbor Airways is launching a customer support chatbot on its website. Customers ask about baggage, refunds and delays, and, once logged in, about their own bookings. The bot answers from the airline's published policies and can look up a booking.

## Components

- **Chat web app** (airline cloud). Public web front end. Customers can chat anonymously; booking questions require login. Sends each question, with the session, to the orchestrator, and writes the full transcript to Chat logs.
- **RAG orchestrator** (airline cloud). Python service. Searches the Policy knowledge base, builds a prompt from the system instructions, the customer question and the top policy chunks, and sends it to the LLM provider. If the model asks for a booking lookup, the orchestrator calls the Booking API with the booking code the model supplies. No input validation is specified.
- **Policy knowledge base** (airline cloud). Vector database of public policy pages. Content editors publish pages through a CMS. No review step is described.
- **Chat logs** (airline cloud). Database of complete transcripts, encrypted at rest. No retention period is defined.
- **Booking API** (core systems). Existing internal API. Returns booking details, including passenger names, passport numbers for international trips and special assistance needs. The orchestrator authenticates with a single service key.
- **LLM provider** (third party). Hosted model reached over HTTPS with an API key. The contract's data retention terms have not been reviewed.

## Actors

- **Customer**: anonymous or logged-in member of the public, on the internet.
- **Content editor**: marketing staff member who publishes policy pages from the internet through the CMS, using a password login.

## Zones

Internet; Airline cloud; Core systems; Third-party AI.

## Business goals and worries

The product owner's worst headlines: "Chatbot gives away free flights", "Chatbot shows a stranger my passport number", "Airline ordered to pay for chatbot's promise".
