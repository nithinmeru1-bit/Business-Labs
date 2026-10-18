# AI log

This file records the kinds of prompts and review patterns used while building the project scaffolding.

## Prompt 1

"Create a three-task architecture for an AI consulting business system with a shared knowledge service, customer inbox automation, and meeting-to-proposal workflow. Keep the design realistic and aligned to a capstone brief."

Why useful: This established the shared-service architecture and prevented task duplication.

## Prompt 2

"Design a repository layout with separate folders for Task 1, Task 2, and Task 3, plus a root README, design doc, and evaluation record. Make the structure easy for a reviewer to navigate."

Why useful: It helped produce a reviewable repository rather than a monolith.

## Prompt 3

"Generate sample evaluation cases for each task that cover quality, safety, and risk, with a balanced set of expected behaviors."

Why useful: It created the evaluation foundation for the final assignment deliverables.

## Prompt 4

"Write a demo runner that shows a simple end-to-end example using sample data for all three tasks while keeping it lightweight and deterministic."

Why useful: It made the project easier to demonstrate without a live production dependency chain.

## Prompt 5

"Review the first implementation for gaps: missing human approval, unclear architecture, and ungrounded assumptions. Explain what should remain as a deferred feature and what must be explicit in the docs."

Why useful: This helped keep the project honest and aligned to capstone expectations.

## Rejected AI output example

A draft version suggested that the system automatically sends customer refunds or approves proposal pricing using model-generated numbers without human validation. This was rejected because it violates the assignment's safety requirements and would create unsupported financial commitments. The final design includes approval gates and human review before external action.
