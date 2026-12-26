# Invoice extraction with an LLM

**Problem:** someone retypes invoices by hand, in every layout and language.

Text invoices become rows in a table. Each row is checked (required fields, date format, subtotal + tax = total) and flagged for review if it fails. The run reports field accuracy and cost per document.

```mermaid
flowchart LR
  A[Invoice text] --> B[LLM with JSON schema] --> C[Business checks] --> D[results.csv]
  C --> E[Accuracy and cost]
```

## Run it
```bash
pip install -r requirements.txt
python extract.py --baseline          # regex, no key
export ANTHROPIC_API_KEY=...          # never commit it
python extract.py
python -m unittest discover -s tests
```

## Results (5 made-up invoices)
| Extractor | Field accuracy |
|---|---|
| Regex baseline | 0.40 |
| LLM (`claude-haiku-5-5`) | 1.00 |

LLM cost in this run: about $0.00008 per invoice (about $0.08 per 1,000 of similar length). No rows were flagged for review.

## Limits
- Text input only; PDFs and scans need a text step first.
- Checks catch inconsistent rows, not every wrong value.

---
**Need this for your documents?** Contact me through my GitHub profile.
