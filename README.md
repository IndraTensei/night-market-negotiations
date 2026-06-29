# Night Market Negotiations

> *The violet gates open. The lanterns flicker. Your purse is heavy with gold... but your wits will decide how much remains.*

A fantasy bartering RPG where you haggle with three magical shopkeepers for legendary items in the Night Market of Aethermere.

## What It Is

Night Market Negotiations is an interactive text game powered by **agent instructions** — no external dependencies, just pure imagination and negotiation strategy.

You enter a mystical bazaar with **50 gold coins** and one mission: acquire three legendary enchanted items before your charm runs out or the shopkeepers lose patience.

## How to Play

Tell your agent: **"Let's play night market"** or **"Open the night market"**

Then use these commands at the stalls:

| Command | What It Does |
|---------|:---|
| `visit <stall>` | Enter Grimshaw's, Sylvereth's, or Kaprikka's stall |
| `offer <gold>` | Make a monetary offer |
| `charm` | Use silver-tongue persuasion (3 charges) |
| `bluff` | Claim to have leverage — risky! |
| `trade` | Offer a secret or favor instead of gold |
| `walk` | Leave (shopkeeper may panic or call your bluff) |
| `status` | Check your gold, items, and charm |

## The Three Shopkeepers

| # | Shopkeeper | Sells | Personality |
|---|-----------|-------|-------------|
| 1 | **Grimshaw the Gnome** | Whispering Compass | Grumpy but fair; respect lowers his guard |
| 2 | **Sylvereth of the Veil** | Moonpetal Potion | Mysterious fae — loves secrets and flattery |
| 3 | **Kaprikka the Goblin** | Ember Cloak | Hyperactive goblin who adores wagers and games |

## Scoring

- Bargain prices → More points
- Untouched charm → Bonus
- All three items → +25 bonus
- Spend under 30 gold → +30 bonus

Achieve the title of **Master Merchant** (120+ points) for glory.

## Quick Tips

- Each shopkeeper has a hidden minimum — test the waters.
- Charm points are precious; save them for when you're close.
- Sylvereth *always* bites on secrets.
- Walking away can soften a shopkeeper... or lock you out forever.

## Compatibility

Works with any agent runtime that supports creative text interaction — Hermes, OpenClaw, and standard LLM platforms.

Part of [Agent Skill Collections](https://github.com/IndraTensei/agent-skill-collections).
