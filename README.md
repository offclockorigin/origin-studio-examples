[![Checksum examples](https://github.com/offclockorigin/origin-studio-examples/actions/workflows/checksums.yml/badge.svg?branch=main)](https://github.com/offclockorigin/origin-studio-examples/actions/workflows/checksums.yml)

# Origin Studio: One-byte SHA-256 demo

Two sample files look almost identical. Change **A** to **B** in one line and the SHA-256 checksum changes. Try it with [OFFCLOCK Origin Studio](https://offclockorigin.com/technology#origin-studio), a free browser tool that processes selected files locally.

## Try the comparison

1. Download [original.txt](original.txt) and [one-byte-changed.txt](one-byte-changed.txt). Save the raw files rather than copying text from the rendered GitHub page.
2. Open [Origin Studio](https://offclockorigin.com/technology#origin-studio). Select `original.txt`, paste the reference below, and select **Create fingerprint**. Expect an exact-byte match.
3. Select `one-byte-changed.txt`, use the same reference, and select **Create fingerprint** again. Expect a mismatch.

**Reference SHA-256 for the original:**

```text
f68a5a6a39d96d9aa654c8edf97590e16a01691b1e73e08297b534f1e185fe15
```

Linux users can also verify both distributed files against [SHA256SUMS](SHA256SUMS) from the repository root: `sha256sum -c SHA256SUMS`.

A match means the file matches the reference bytes. It does not prove that the file is safe or who created it. For a real download, get the checksum from a publisher or another source you trust.

This repository contains example files only, not Origin Studio's source code. [Official website](https://offclockorigin.com/) · [Product walkthrough](https://offclockorigin.com/videos/origin-demo)

## Official OFFCLOCK links

[Website](https://offclockorigin.com/) · [CLOCK OUT](https://offclockorigin.com/play) · [Origin Forge](https://offclockorigin.com/forge) · [X](https://x.com/OffclockOrigin) · [Telegram](https://t.me/offclockoriginofficial) · [YouTube](https://www.youtube.com/@OffClockOrigin)

Project reference: [Whitepaper](https://offclockorigin.com/whitepaper) · [Tokenomics](https://offclockorigin.com/tokenomics) · [Official OFFC/SOL chart](https://dexscreener.com/solana/FRuyG5ukixzwhagn5nX1ywR2G2DjMXGcwJXMX6iXQtYE). No token or wallet is needed for this demo.

## Keep exploring

Read the [OFFCLOCK technology guide](TECHNOLOGY.md) for Origin Studio, the seven community tools, and Origin Forge. To rerun the three repository checks with Python 3, use `python3 test_examples.py` from this folder.


## Origin Forge: File encryption walkthrough

[Watch the 20-second demo (MP4)](./origin-forge-encryption-demo.mp4) to see a sample file encrypted in the browser, downloaded as a vault, then decrypted to restore the original. The video is captioned and has no audio.

[Try Origin Forge](https://offclockorigin.com/forge). Keep your password safe: a lost vault password cannot be recovered.


## Public forensic tools catalog

OFFCLOCK Origin Studio version 1 is listed in the [NIST Computer Forensics Tools & Techniques Catalog (Hash Analysis)](https://toolcatalog.nist.gov/search/index.php?all_tools=all&ff_id=8&1%5B%5D=any&2%5B%5D=any&3%5B%5D=any&4%5B%5D=any&5%5B%5D=any&6%5B%5D=any&7%5B%5D=any). The catalog entry links to this example repository and the official product walkthrough.

The entry contains developer-reported information. Inclusion does not mean NIST endorsement, certification, or independent testing of Origin Studio, OFFCLOCK Origin, or the OFFC token. The demo is free without a wallet or token purchase; see the [project risk disclosure](https://offclockorigin.com/risks) for separate token information.
