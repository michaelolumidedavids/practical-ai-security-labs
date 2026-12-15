# Change request CR-118: vouchers and email confirmations (fictional)

**Requested by:** Customer Experience product team

1. When a customer's flight is delayed by more than three hours, the chatbot may issue a travel voucher of up to 200 US dollars. The orchestrator gets a new tool, `issue_voucher(booking_code, amount, reason)`, which calls the internal **Voucher service** (core systems).
2. After issuing a voucher, the chatbot emails a confirmation using a third-party **Email delivery** service. The tool is `send_email(to, subject, body)`.
3. Target release: four weeks from today.

The request does not say who checks the delay, which booking the voucher is for, or which email address is used.
