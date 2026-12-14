# The Funniest Excuse You Overslept With

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/muhammadaldy198/velvet-alarm-2046/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/muhammadaldy198/velvet-alarm-2046/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

**Repository:** [muhammadaldy198/velvet-alarm-2046](https://github.com/muhammadaldy198/velvet-alarm-2046)

A make.fun entry that generates the funniest, freshest excuse for oversleeping.

## The Winning Excuse

```
My skeleton tried to leave without me and I had to wrestle it back into bed
```

**Runner-up:**
```
My bed achieved sentience at 3 AM and we've been negotiating my release ever since
```

## Strategy

This entry follows a rigorous comedy selection process:

1. **Pool Generation**: 28 candidates across 8 comedic clusters
   - Absurd physics
   - Existential/philosophical
   - Animal chaos
   - Tech failure (specific moments)
   - Body betrayal
   - Surreal domestic
   - Historical callback
   - Food disaster

2. **Culling Phase**: Eliminate generic alarm/snooze jokes, prefer specific moments with visceral detail

3. **Final Duel**: Top 4 finalists compete on:
   - Specificity (concrete moment vs vague concept)
   - Visual/visceral comedy (can you picture it?)
   - Freshness (unexpected angle)
   - Active scene (something happening vs static description)

4. **Winner Selection**: "My skeleton tried to leave without me" wins on all criteria:
   - Ultra-specific physical comedy
   - Strong visual (wrestling your own skeleton)
   - Fresh take (body horror lite, not alarm-related)
   - Active scene with implied resolution (bed won)

## Usage

```bash
python3 main.py
```

Output written to `/output/entry.txt` (exactly one line, under 200 characters).

## Testing

```bash
python3 test_entry.py
```

Tests verify:
- Deterministic output
- Single line under 200 chars
- Stdlib only (no external dependencies)
- Specific content (no generic alarm jokes)
- File creation at `/output/entry.txt`

## Requirements

- Python 3.6+
- Standard library only

## License

MIT License - See [LICENSE](LICENSE)
