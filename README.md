# Counterpoint Generator

Generates two-voice musical counterpoint that obeys the rules of Western
voice-leading. Each voice is built as a sequence of diatonic pitches; a sequence
is accepted only if it satisfies both the melodic rules for a single line and
the harmonic rules between the two lines. Invalid candidates are rejected and
regenerated until a valid pair is found.

It can also build a **"mobius strip"** counterpoint: a line whose retrograde
(played backwards) still forms valid counterpoint against itself.

## Pitch encoding

Pitches are integers on a C-major scale: `0 = C, 1 = D, 2 = E, 3 = F, 4 = G,
5 = A, 6 = B`, with `7` wrapping to the octave. Interval sizes are measured in
these diatonic steps.

## Rules enforced

**Melodic** (`is_valid_motion`):
- The line begins on the tonic (C).
- Motion is mostly stepwise; large leaps are disallowed and a leap must be
  recovered by stepwise motion in the opposite direction.
- No immediate note repetition.

**Harmonic** (`is_valid_counterpoint`):
- Vertical intervals must be consonant (unison, third, fourth, fifth).
- No parallel fifths or octaves.
- No direct ("hidden") leaps into a perfect fifth or octave.
- Stepwise dissonances are permitted as passing tones on weak beats.
- Handles mixed species (different note counts per beat between the voices).

## Usage

```bash
python main2.py
```

You'll be prompted for a name and a series length, then asked whether to create
a mobius strip. The resulting pitch sequences are printed to the terminal.

Because generation is by rejection sampling (an entire new series is drawn on
each failed attempt), very long series become impractical — lengths up to ~16
are comfortable.

## Project layout

| File | Responsibility |
| --- | --- |
| `main2.py` | Command-line entry point |
| `counterpoint_series.py` | `Counterpoint_series` — orchestrates the two voices and the mobius strip |
| `note_series.py` | `Note_Series` — one voice as a sequence of notes |
| `note.py` | `Note` — a single pitch and its context |
| `basic_functions.py` | Series generation, fixing, and pitch→note conversion |
| `is_valid_motion.py` | Melodic (single-line) rule checks |
| `is_valid_counterpoint.py` | Harmonic (between-voice) rule checks |
| `reroll_counterpoint.py` | Rejection-sampling logic that rerolls until valid |

## Notes

A personal project for exploring how the rules of species counterpoint can be
expressed as code.
