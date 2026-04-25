# Invoice Payment Optimization Agent

## Team
- Name(s): Dat Dang Nguyen (update with full team list if needed)
- Project track: Implementation Track

## Project Description
This project is a production-ready multi-agent system for invoice payment optimization using LangGraph + LangChain.  
It automates validation, urgency scoring, cash flow optimization, payment method selection, risk/policy checks, decisioning, and payment execution with human-in-the-loop routing when confidence or policy rules require review.

## Architecture
Workflow:

`START -> validation_agent -> urgency_agent -> optimization_agent -> payment_method_agent -> risk_agent -> decision_agent -> (human_node | execution_agent) -> END`

State fields:
- `invoice`
- `validated_invoice`
- `urgency_score`
- `optimal_payment_date`
- `payment_method`
- `risk_flag`
- `approval_required`
- `decision`
- `confidence_score`
- `payment_status`

Guardrails:
- Max auto payment: `$500`
- Unknown/new vendors: approval required
- Suspicious/duplicate invoices: risk flagged
- Decision and execution are logged

Metrics tracked:
- `cost_saved`
- `payment_errors`
- `approval_rate`
- `automation_rate`

## Database Design (PostgreSQL / Supabase)
Schema file: `db/schema.sql`

Tables:
- `invoices(id, vendor_id, amount, due_date, status)`
- `vendors(id, name, criticality_score, payment_preference)`
- `payments(id, invoice_id, method, status, executed_at)`

## How to Run
1. Create a virtual environment and install:
   - `pip install -e .`
2. Optional env vars:
   - `OPENAI_API_KEY=...` (for real LLM decision node)
   - `DATABASE_URL=postgresql://user:pass@host:5432/dbname`
3. Run sample:
   - `python main.py`
4. Run test:
   - `pytest`

## Notes
- Stripe integration is mocked in `tools/payment_tools.py` via `stripe_payment_api()`.
- If no OpenAI key is provided, the decision agent uses a deterministic LangChain-compatible fallback.
