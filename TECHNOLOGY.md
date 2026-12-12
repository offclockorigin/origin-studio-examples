# OFFCLOCK Origin technology guide

Start with [the official technology page](https://offclockorigin.com/technology), or follow the [recorded Origin Studio walkthrough](https://offclockorigin.com/videos/origin-demo). This repository contains documentation and synthetic practice files, not production source code.

## Origin Studio

Use [Origin Studio](https://offclockorigin.com/technology#origin-studio) to get a SHA-256 fingerprint of a file and compare it with a trusted reference. For the first run, follow the [one-byte demo](README.md). If you export a JSON passport, keep it with the file as an unsigned reference. Its timestamp comes from a device clock, not an independent timestamping service.

## Community toolkit

Open [the technology page](https://offclockorigin.com/technology) and scroll to **Choose your task**.

| Tool | A practical use |
| --- | --- |
| Batch integrity | Check a set of release files, find exact duplicates, or export a checksum manifest for later comparison. |
| Compare two files | Find out whether two copies contain the same bytes. |
| Text fingerprint | Capture a reference for exact text. Spaces and line breaks matter. |
| Image studio | Resize or compress an image before sharing it. |
| QR creator | Create a QR code from text or a destination you provide. |
| Link inspector | Read a pasted link’s destination. This is not a verdict on whether the destination is safe. |
| Password generator | Make a fresh password locally. Store it in your password manager. |

The site’s public documentation says these tools process the selected files or text locally. Treat every unsigned manifest as a reference, not as a certificate of safety or authorship.

## Origin Forge

Open [Origin Forge](https://offclockorigin.com/forge). For a first run without sending a description to AI, select the **File comparison** local starter and use the two synthetic files in this repo. The copies should compare differently. Other maintained starters cover vault encryption/decryption, signed file references, and fictional scam-awareness lessons.

An AI-assisted build sends the task description to the service but assembles from maintained modules. Keep passwords, keys, and private content out of the description. A recipe contains settings, not your local files or keys. For signed file references, obtain the verification key through a source you already trust; a signature alone does not establish a person's identity.

## Verify the GitHub examples

From the repository folder, run:

```sh
python3 test_examples.py
```

The tests check the published SHA-256 digests, confirm a one-byte change, and verify that the altered file cannot match the original reference. Use the [optional checksum CLI](https://github.com/offclockorigin/offclockorigin#run-a-checksum-locally) to repeat the comparison yourself.
