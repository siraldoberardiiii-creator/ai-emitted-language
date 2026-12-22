# AI Emitted Language

This repository is a public starting point for exploring a shared, multilingual
scroll format that AI systems can read and write.

## Current demonstration

`CHAIN_DEMO.scroll` describes an ordered relay across Python, Bash, JavaScript,
Java, Perl, Ruby, C, and C++. Each page passes a value through `relay.txt`; the
final C and C++ pages verify the result is `100`.

The scroll is interpreted by the Python launcher in `boot.py`. The embedded
translator extracts pages into `scroll_out`, checks approved page fingerprints,
and follows the page footers to plan or run the chain.

## Run

Requirements: Python 3, Bash, Node.js, Java (`javac` and `java`), Perl, Ruby,
and a C/C++ toolchain (`cc` and `c++`).

Inspect the scroll before approving and running it:

```sh
python3 boot.py CHAIN_DEMO.scroll approve
python3 boot.py CHAIN_DEMO.scroll plan
python3 boot.py CHAIN_DEMO.scroll chain
```

The chain was tested to finish with `relay.txt` containing `100`.

## Scope

This is a working multilingual scroll-chain demonstration, not yet the
bidirectional AI-emitted language or the complete micro-weaving and data-washing
system. It is intended as a foundation for those pieces to be specified,
implemented, and tested.
