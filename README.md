# Multi-Turn Appointment Booking Assistant

## Overview
Stateful LLM-powered conversational assistant designed for structured slot-filling and intent management.

## Key Features
- Multi-turn flow handling
- Slot-filling memory
- Intent switching
- Structured JSON output
- Deterministic availability validation
- Hallucination guardrails

## Architecture
LLM handles:
- Intent classification
- Natural language generation
- Slot extraction

Rule layer handles:
- Availability validation
- Fallback logic
- State updates

## Edge Case Handling
- Missing slots
- Invalid time
- Intent switching
- Out-of-scope questions

## Improvements
- Add RAG for FAQ
- Add persistent session storage
- Add evaluation metrics
