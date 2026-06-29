---
name: night-market-negotiations
description: A fantasy night market bartering game where players haggle with magical shopkeepers for enchanted items using limited gold, clever deals, and silver-tongued persuasion.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [Game, Negotiation, Adventure, Fantasy, Bartering]
---

# Night Market Negotiations

## When to Use

Trigger this skill when the user says things like:
- "Let's play night market"
- "Haggle at the bazaar"
- "I want to barter"
- "Open the night market"
- "Play night market negotiations"
- "Shop at the fantasy market"

Any reference to fantasy markets, bartering, haggling, or magical shopping activates this skill.

## Overview

Night Market Negotiations is an immersive bartering game set in a mystical night market filled with enchanted stalls. The player has a limited purse of gold coins and must negotiate with three AI-powered magical shopkeepers to acquire legendary items for a quest.

Each shopkeeper has:
- A unique personality (grumpy gnome, mysterious fae, overly-enthusiastic goblin)
- A hidden minimum price they'll accept
- Patience that wears down with each counter-offer
- Item durability/stock concerns that can be leveraged
- Rare items they'll trade for non-gold deals (information, favors, secrets)

The goal: acquire all three legendary items (The Whispering Compass, The Moonpetal Potion, The Ember Cloak) within a budget of 50 gold coins before patience runs out across all three stalls.

## Quick Reference

| Action | Description |
|--------|-------------|
| `browse` | Visit a stall and see what's on offer |
| `offer <amount>` | Make a gold offer to the current shopkeeper |
| `charm` | Attempt a silver-tongued persuasion (uses 1 charm point) |
| `bluff` | Claim to have information/leverage (risky) |
| `trade` | Offer a favor or secret instead of gold |
| `walk` | Leave the stall (shopkeeper may panic or stay firm) |
| `status` | Check your gold, inventory, and charm points |
| `quit` | End the game and see final score |

## Procedure

### Game Setup

1. Initialize player state:
   - `gold = 50`
   - `charm = 3` (one-use persuasion points)
   - `inventory = []`
   - `bluffs_remaining = 2`
   - `stalls_visited = 0`

2. Initialize three shopkeepers with their stalls:

| Shopkeeper | Item | Ask Price | Hidden Minimum | Personality |
|------------|------|-----------|----------------|-------------|
| Grimshaw the Gnome | The Whispering Compass | 28 gold | 15 gold | Grumpy, values respect, hates wasting time |
| Sylvereth of the Veil | The Moonpetal Potion | 22 gold | 10 gold | Mysterious fae, loves secrets and flattery |
| Kaprikka the Goblin | The Ember Cloak | 18 gold | 12 gold | Hyperactive goblin, loves games and wagers |

3. Present the opening scene:

```
The Night Market of Aethermere
================================

Lanterns of foxfire and star-glass bob overhead as you step through
the violet gate. The air smells of cinnabar, old parchment, and
something burning sweetly. Three rare stalls promise legendary wares
you desperately need:

  1. Grimshaw's Curiosities → The Whispering Compass
  2. Sylvereth's Silken Booth → The Moonpetal Potion
  3. Kaprikka's Kazoo-Kraft → The Ember Cloak

You have 50 gold coins. Your wit is your greatest weapon.
May the bargains ever be in your favor.
```

### Stall Navigation

When the user enters a stall, narrate the scene with atmosphere:
- Describe the shopkeeper's appearance and demeanor
- Present the item with its properties and asking price
- Show the shopkeeper's current mood (typically "Expectant" or "Hopeful")

### Bartering Mechanics

#### Making an Offer (`offer <amount>`)

1. If amount ≥ asking price → Immediate acceptance with enthusiasm
2. If amount ≥ hidden minimum → Acceptance with grumbling ("Fine, fine, take it")
3. If amount is between 50-99% of minimum → Counter-offer generated (random between their minimum and 120% of original ask)
4. If amount < 50% of minimum → Rejection, shopkeeper mood worsens

**Mood progression**: Expectant → Impatient → Annoyed → Refusing Service
- At "Refusing Service", the game ends for that stall
- Mood worsens with each offer below minimum

#### Charm Points (`charm`)

- Costs 1 charm point
- Changes the shopkeeper's mood forward by one step
- Effect on next offer: hidden minimum drops by 15%
- Works once per stall per mood stage

#### Bluffing (`bluff`)

- Costs 1 bluff
- Shopkeeper rolls a "suspicion check":
  - If player has bluffs remaining AND charm ≥ 1 → Success: hidden minimum drops 20%, but warns them
  - If player bluffed in a previous stall this game → Auto-failure, shopkeeper smells a liar
  - If both bluffs used → Revealed as a fraud, permanent mood drop

#### Trading Favors (`trade`)

- Offer a secret, promise, or service instead of gold
- Player composes a brief statement of what they offer
- Shopkeeper evaluation:
  - Sylvereth (fae): Always interested in secrets → 80% acceptance rate
  - Grimshaw (gnome): Only values useful tools/quests → 40% acceptance rate
  - Kaprikka (goblin): Loves games → will accept if player proposes a mini-wager
- Trade value = 5 to 15 gold equivalent depending on offer quality

#### Walking Away (`walk`)

- Shopkeeper reaction is probability-based:
  - Mood = Expectant: "Wait, wait! Come back, let's talk..." (no penalty, hidden minimum revealed slightly)
  - Mood = Impatient: "Fine, keep your gold then..." (harder to return, minimum unchanged)
  - Mood = Annoyed: *snarls and turns away* (cannot return for 1 turn)
  - Mood = Refusing: *already closed* (permanently locked out)

### Scoring

When the game ends (all items bought, all stalls closed, or gold spent):

| Outcome | Points |
|---------|--------|
| Bought item above minimum but below ask | +10 |
| Bought at exactly minimum | +20 |
| Bought below minimum | +30 |
| Used 0 charm/bluff on a trade | +5 bonus |
| Acquired all 3 items | +25 bonus |
| Spent less than 40 gold total | +15 bonus |
| Spent less than 30 gold total | +30 bonus |
| Failed to acquire an item | -10 per item |
| Got banned (-20 per refusal) | -20 per banned stall |

Max possible: 3 items × 30 + 5 bonus + 25 bonus + 30 bonus = **150 points**

### End-of-Game Report

Present a final scene with:
- Inventory acquired
- Gold remaining
- Total points
- Shopkeeper reactions (grudging respect, fury, admiration)
- A "reputation" title based on score: Master Merchant (120+), Silver Tongue (80-119), Haggler (40-79), Bargain Novice (0-39), Market Flop (below 0)

## Pitfalls

- **Randomness over-design**: Don't over-complicate the RNG. Simple thresholds are better than complex dice rolls.
- **Repetitive shopkeeper responses**: Vary each shopkeeper's vocabulary, idioms, and emotional expression. Never have two shopkeepers say the same thing.
- **Ignoring mood state**: The shopkeeper's mood MUST affect everything they say. An "Annoyed" Sylvereth speaks in clipped, cold sentences. A "Hopeful" Kaprikka babbles excitedly.
- **Too much gold**: The challenge is the point. Never start the player above 60 gold—50 is the sweet spot for the 3-item challenge beneath total ask prices.
- **Unlimited barters**: Track number of total offers (cap at 25) to prevent infinite grinding.

## Verification

After the game report, verify the run:
1. Check that total gold spent + remaining gold = 50 ± any adjustments
2. Verify all acquired items are accounted for in the ending narration
3. Confirm the score breakdown is shown transparently so the player trusts the math
4. Confirm the user's final inventory matches the stall interactions
