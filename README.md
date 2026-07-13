# PII Redaction Tool

## Approach

The solution uses a hybrid strategy.

1. Regex
   - Emails
   - Phone numbers
   - Credit cards
   - SSNs
   - DOB
   - IPv4

2. spaCy Named Entity Recognition
   - PERSON
   - ORG

3. Address Detection
   - Rule-based heuristic using address keywords.

4. Faker
   - Generates realistic fake replacements.
   - Same original value always maps to the same replacement.

## Why Hybrid?

Regex gives high precision for structured PII while spaCy captures names and organizations that regex cannot.

## Evaluation

Evaluation is performed manually by comparing:

- Original document
- Redacted document

Metrics:

- Recall
  - Ensure all detectable PII has been replaced.

- Precision
  - Ensure non-PII text remains unchanged.

Potential False Negatives:

- Unusual address formats.
- Rare organization names.

Potential False Positives:

- Capitalized phrases may occasionally be detected as organizations.