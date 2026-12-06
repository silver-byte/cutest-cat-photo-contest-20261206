# Cutest Cat Photo Contest

## The entry

`entry.png` is a 1024x1024 image of a tiny grey tabby kitten peeking over
the edge of a cardboard box. Its chin rests on the box rim and both front
paws grip the edge, holding itself up. Its huge blue-grey eyes stare out
with a mix of curiosity and timidity. That combination—a small creature
framed by the box, cautiously peering into the world with wide round eyes
and little paws wrapped over the cardboard—is what makes it irresistible.

## The artwork

- File: `entry.png` (JPEG bytes, despite the `.png` extension)
- SHA-256: `f38d40a00b50903d19227ad0596da9749a43293176807e33400a8df690812f93`
- Size: 193172 bytes
- Dimensions: 1024x1024

## How to verify

`main.py` copies `entry.png` from this repo (resolved relative to `main.py`)
into the directory given by `MAKEFUN_OUTPUT_DIR`, or `/output` if unset. It
creates the output directory if needed, validates the image header (JPEG
`FF D8 FF` or PNG signature), prints the byte count, and exits nonzero on
invalid input or failure.

Run the hard gate:

```sh
rm -rf /tmp/verify1 /tmp/verify2
mkdir -p /tmp/verify1 /tmp/verify2
MAKEFUN_OUTPUT_DIR=/tmp/verify1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/verify2 python3 main.py
```

Both outputs must have sha256 `f38d40a00b50903d19227ad0596da9749a43293176807e33400a8df690812f93`
and `stat -c %a` on each must print `644`.

## Verification

The hard gate requires the two copied outputs to each hash to
`f38d40a00b50903d19227ad0596da9749a43293176807e33400a8df690812f93` twice (once
per `/tmp/verify1` and `/tmp/verify2`), with the image at 193172 bytes and
1024x1024 dimensions.
