# N3 question archive (rebuild, 2026-12-22)

Source: Google Drive file `WhatsApp Chat with Needed 3` (SHA-256
`5c98a491e6a70a4d75807bddeb72494272e8726d4bcc62f8d1643f0ebbc696fa`),
8 WhatsApp photographs + 1 chat export. The source files are not committed
(`archives/` is ignored); the SHA-256 of each photo is in its data file.

Rebuild rules:

- Questions only. No answers and no worked solutions.
- Printed wording, spelling, numbers and marks are copied as printed.
- One record per printed question in `records/<page_id>.jsonl`.
- Page text in `pages/<page_id>.txt` holds the printed page wording and page notes.
- Every question was read against its page image on 2026-12-22.
- Status `AI_VERIFIED_COMPLETE`: all printed wording of the question was read
  from the page image by the agent. Status `RECOVERY_REQUIRED`: some printed
  part is missing from the photograph and must be read again.
- Handwritten working on a page is not question content; it is recorded in the
  page notes only. It is not an answer record.

Rebuild the files with `python3 work001/build_n3.py`.
