# Illustrative case: IT inquiry triage

This is a hypothetical deployment scenario, not a customer case or measured outcome.

## Discover and redesign
Map the current process using SIPOC: requester supplies an inquiry; service desk classifies it; resolver investigates; requester receives an answer. Establish baseline handling time, routing accuracy, escalation rates and rework before introducing AI.

## Pilot
Use synthetic inputs first. AI suggests a catalog route and a human validates it. Start with low-risk triage; never let a model grant access, reset credentials or send messages. Compare to a deterministic baseline on held-out labeled cases.

## Scale gate
Agree on target routing accuracy, critical misrouting limits, p95 latency and cost per inquiry with the process owner. Review failures and override rates. Pilot with authorized data only after security and privacy approval; expand only when acceptance criteria are met.

## Value hypothesis
Monthly time saved = monthly eligible volume × (baseline handling minutes − assisted handling minutes) / 60. Subtract review, rework and model costs to estimate net benefit. No ROI is asserted without observed data.
