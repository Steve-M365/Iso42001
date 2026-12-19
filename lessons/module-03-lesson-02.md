# Module 3, Lesson 2 — Data for AI: Quality, Provenance and Privacy

## Learning outcome
Specify data controls for AI — quality, lineage, lawful basis, minimisation
and retention — across training, retrieval and prompt data.

## Script
Every AI output is downstream of data decisions. This lesson covers data
quality, provenance and privacy. Quality first. Define what good looks like
for each use: accuracy, completeness, timeliness, representativeness and
freedom from known bias. A retrieval system answering member questions from
stale product disclosure documents is not a model problem; it is a data
ownership problem. Assign a data owner, a refresh cycle and a quality check
before content reaches the index. Second, provenance. You should be able to
answer, for any dataset or document set: where did it come from, who
approved its use, what transformations were applied, and which model or
agent consumed it. Lineage is what lets you respond when a vendor changes a
model, a regulator asks a question, or an output causes harm. Third,
privacy. AI does not create a new lawful basis. Collect and use personal
information only for a permitted purpose, minimise what enters prompts,
embeddings and logs, and treat prompts and outputs as records that may
contain personal information. Redact before sending to external services,
control retention, and know whether the provider trains on your data.
In a super fund, member data demands the highest bar: classification,
encryption, access control and deletion you can prove. Next lesson, we put
controls around the whole AI lifecycle. Document the decision, the owner and the review date, so the next person can reconstruct why this data was trusted.

## Key points
- Data owner, refresh cycle and quality gate before indexing or training
- Provenance: source, approval, transformations, consumers
- Prompts, embeddings and logs are records; minimise and redact personal data

## Artefact
AI data register and quality gate (templates/ai-competence-matrix.md,
data section).

## Quiz (original)
1. A chatbot cites a superseded fee schedule. The primary control failure is:
   A) Prompt wording B) Data ownership and refresh C) Model size
   D) User training. Answer: B.
2. Before sending member records to an external AI service you must confirm:
   A) The demo looked good B) Lawful purpose, minimisation, retention and
   whether the provider trains on the data C) The price per token
   D) The logo. Answer: B.
