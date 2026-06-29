#!/usr/bin/env python3
"""
Night Market Negotiations — Game Seed Generator
Generates randomized shopkeeper states for each new game.
"""
import random
import json
import sys

def generate_game():
    """Generate a unique game configuration."""
    shopkeepers = [
        {
            "name": "Grimshaw the Gnome",
            "title": "Grimshaw's Curiosities",
            "item": "The Whispering Compass",
            "item_description": "A compass that points not north but toward what you truly seek.",
            "asking_price": random.randint(25, 32),
            "minimum_price": random.randint(12, 18),
            "personality": "grumpy",
            "speech_style": "gruff, clipped sentences, grudging respect for fair deals",
            "weakness": "respect",
            "mood_phrases": {
                "Expectant": "Hmph. Finally. Admire anything?",
                "Impatient": "I haven't got all night. expires at dawn.",
                "Annoyed": "You're wasting my time. Last chance before I shutters.",
                "Refusing": "*turns sign to CLOSED without another word*"
            }
        },
        {
            "name": "Sylvereth of the Veil",
            "title": "Sylvereth's Silken Booth",
            "item": "The Moonpetal Potion",
            "item_description": "Brewed under three full moons. Drinker sees through illusions for 7 hours.",
            "asking_price": random.randint(18, 26),
            "minimum_price": random.randint(8, 14),
            "personality": "mysterious",
            "speech_style": "flowing, archaic wordplay, loves metaphors and riddles",
            "weakness": "secrets",
            "mood_phrases": {
                "Expectant": "The moonlit threads shimmer... for you or for another?",
                "Impatient": "The silken hours wane. Decide, mortal.",
                "Annoyed": "Veils have teeth, dear shopper. Do not mistake courtesy for patience.",
                "Refusing": "*the silk curtains draw shut of their own accord*"
            }
        },
        {
            "name": "Kaprikka the Goblin",
            "title": "Kaprikka's Kazoo-Kraft",
            "item": "The Ember Cloak",
            "item_description": "Woven from phoenix down. Wearer is immune to fire for one hour.",
            "asking_price": random.randint(15, 23),
            "minimum_price": random.randint(10, 16),
            "personality": "hyperactive",
            "speech_style": "rapid-fire, caps, exclamation points, gamer energy",
            "weakness": "games",
            "mood_phrases": {
                "Expectant": "OH! A CUSTOMER! Am I late?! I'm never late! Look at THIS!",
                "Impatient": "Come come COME! Tick tock! The embers cool! The cloak shrinks! ACT!",
                "Annoyed": "Ugh fine FINE you know what the cloak's fine YOUR ATTENTION SPAN though...",
                "Refusing": "*disappears in a puff of sparkly green smoke. Just 'poof'. Gone.*"
            }
        }
    ]

    game_state = {
        "player": {
            "gold": 50,
            "charm": 3,
            "bluffs": 2,
            "inventory": [],
            "total_spent": 0,
            "points": 0,
            "items_failed": 0,
            "stalls_banned": 0,
            "bluff_used_stalls": []
        },
        "shopkeepers": shopkeepers,
        "turn": 0,
        "max_turns": 25
    }

    return game_state

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--quiet":
        game = generate_game()
        print(json.dumps(game))
    else:
        game = generate_game()
        print(json.dumps(game, indent=2))

if __name__ == "__main__":
    main()
