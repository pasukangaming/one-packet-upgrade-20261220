# One Packet, One Genius Upgrade: The Golden Yolk Emulsion

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Python 3](https://img.shields.io/badge/python-3-blue.svg)
![make.fun entry](https://img.shields.io/badge/make.fun-entry-orange.svg)

A make.fun entry for **One Packet, One Genius Upgrade**
(`u-bryanphan-one-packet-one-genius-upgrade-2ed9c040`).

## The sentence

> Temper a golden egg yolk with hot noodle broth, whisk it back in off
> the heat, and watch the packet turn silky, rich, and glossy, clinging
> like carbonara to every slurp.

## Why this upgrade

One egg yolk is the cheapest restaurant trick in the kitchen. Tempered
with hot broth so it never scrambles, then whisked back in off the heat,
it emulsifies the thin, salty soup into a glossy sauce that coats every
strand instead of pooling at the bottom of the bowl. No extra shopping,
no special equipment: one yolk, one whisk, and a packet that suddenly
eats like carbonara.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The tests check the character gate, the single-sentence shape, and that
the sentence actually names the egg-yolk upgrade and the noodles.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program validates that the entry is a single English sentence of at
most 180 characters before writing it as UTF-8 to `/output/entry.txt`.
The sentence is 169 characters, inside the gate with room to spare.
