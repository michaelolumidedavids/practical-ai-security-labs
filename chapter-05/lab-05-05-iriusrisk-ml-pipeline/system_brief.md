# System brief: card fraud scoring (fictional)

A card issuer scores every card authorisation in under 50 milliseconds.

- **Card network** sends each authorisation request and receives approve or decline.
- **Scoring service** (real-time zone) reads customer features from the **Feature store**, loads the current model from the **Model registry** at start-up, and returns a decision with a detailed reason code. If the model fails to load or times out, the service currently approves the transaction.
- **Training pipeline** (training zone) runs nightly. It reads the **Labelled history**: transactions labelled as fraud or genuine by **Fraud analysts** and by chargeback outcomes. Analysts can relabel transactions in bulk; label changes are not reviewed.
- Feature engineering code turns history into features; the same feature definitions feed the Feature store used at scoring time.
- Each night's model is evaluated against the current one and, if better on the test set, published to the Model registry. Any data scientist can also publish manually. Models are not signed.
- Drift is not monitored. Data scientists look at accuracy monthly.
