import fitz
import re
import spacy
from faker import Faker

fake = Faker()
nlp = spacy.load("en_core_web_lg")

person_map = {}
email_map = {}
phone_map = {}
company_map = {}

EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

PHONE_REGEX = r"(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?)?\d{3,4}[\s-]?\d{4}"

def fake_person(x):
    if x not in person_map:
        person_map[x] = fake.name()
    return person_map[x]

def fake_company(x):
    if x not in company_map:
        company_map[x] = fake.company()
    return company_map[x]

def fake_email(x):
    if x not in email_map:
        email_map[x] = fake.email()
    return email_map[x]

def fake_phone(x):
    if x not in phone_map:
        phone_map[x] = fake.phone_number()
    return phone_map[x]


doc = fitz.open("input.pdf")

for page in doc:

    txt = page.get_text()

    ####################################################
    # Regex
    ####################################################

    for m in re.finditer(EMAIL_REGEX, txt):
        old = m.group()
        new = fake_email(old)

        for r in page.search_for(old):
            page.add_redact_annot(
                r,
                text=new,
                fill=(1,1,1)
            )

    for m in re.finditer(PHONE_REGEX, txt):
        old = m.group()
        new = fake_phone(old)

        for r in page.search_for(old):
            page.add_redact_annot(
                r,
                text=new,
                fill=(1,1,1)
            )

    ####################################################
    # spaCy
    ####################################################

    d = nlp(txt)

    for ent in d.ents:

        if ent.label_ == "PERSON":
            new = fake_person(ent.text)

        elif ent.label_ == "ORG":
            new = fake_company(ent.text)

        else:
            continue

        rects = page.search_for(ent.text)

        for r in rects:
            page.add_redact_annot(
                r,
                text=new,
                fill=(1,1,1)
            )

    ####################################################
    # Apply
    ####################################################

    page.apply_redactions()

doc.save(
    "output_redacted.pdf",
    garbage=4,
    deflate=True
)

doc.close()

print("Done!")