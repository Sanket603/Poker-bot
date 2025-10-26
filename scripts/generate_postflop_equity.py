#!/usr/bin/env python3
"""
Generate postflop_equity.json with equity ranges and recommendations for major hand categories.
Provides practical GTO-based guidance for postflop decision making.
"""

import json
from pathlib import Path


def generate_postflop_equity():
    """
    Generate postflop equity data for all major hand categories.
    Includes equity ranges, descriptions, recommended actions, and strength ratings.
    """
    
    postflop_equity = {
        "QUADS": {
            "equity_range": [99.0, 100.0],
            "description": "Four of a kind - nearly unbeatable hand",
            "recommended_action": "BET_75_POT",
            "strength": "nuts"
        },
        
        "STRAIGHT_FLUSH": {
            "equity_range": [99.0, 100.0],
            "description": "Five cards in sequence, all same suit - best possible hand",
            "recommended_action": "BET_75_POT",
            "strength": "nuts"
        },
        
        "FULL_HOUSE": {
            "equity_range": [90.0, 99.0],
            "description": "Three of a kind plus a pair - very strong hand",
            "recommended_action": "BET_75_POT",
            "strength": "very_strong"
        },
        
        "FLUSH": {
            "equity_range": [75.0, 95.0],
            "description": "Five cards of the same suit - strong hand",
            "recommended_action": "BET_60_POT",
            "strength": "strong"
        },
        
        "STRAIGHT": {
            "equity_range": [70.0, 90.0],
            "description": "Five cards in sequence - strong hand",
            "recommended_action": "BET_60_POT",
            "strength": "strong"
        },
        
        "SET": {
            "equity_range": [75.0, 95.0],
            "description": "Three of a kind using a pocket pair - very strong disguised hand",
            "recommended_action": "BET_60_POT",
            "strength": "very_strong"
        },
        
        "TRIPS": {
            "equity_range": [65.0, 85.0],
            "description": "Three of a kind using one hole card - strong but more visible",
            "recommended_action": "BET_50_POT",
            "strength": "strong"
        },
        
        "TWO_PAIR": {
            "equity_range": [60.0, 80.0],
            "description": "Two different pairs - good hand, vulnerable to straights/flushes",
            "recommended_action": "BET_50_POT",
            "strength": "good"
        },
        
        "OVERPAIR": {
            "equity_range": [65.0, 85.0],
            "description": "Pocket pair higher than all board cards - strong hand",
            "recommended_action": "BET_60_POT",
            "strength": "strong"
        },
        
        "TOP_PAIR_TOP_KICKER": {
            "equity_range": [55.0, 75.0],
            "description": "Highest board card paired with your best kicker (usually Ace) - good hand",
            "recommended_action": "BET_50_POT",
            "strength": "good"
        },
        
        "TOP_PAIR_GOOD_KICKER": {
            "equity_range": [50.0, 70.0],
            "description": "Highest board card paired with a decent kicker (K, Q, J) - decent hand",
            "recommended_action": "BET_40_POT",
            "strength": "medium"
        },
        
        "TOP_PAIR_WEAK_KICKER": {
            "equity_range": [40.0, 60.0],
            "description": "Highest board card paired with a weak kicker - marginal hand",
            "recommended_action": "CHECK_CALL",
            "strength": "medium"
        },
        
        "SECOND_PAIR": {
            "equity_range": [35.0, 55.0],
            "description": "Second highest board card paired - marginal hand",
            "recommended_action": "CHECK_CALL",
            "strength": "medium"
        },
        
        "THIRD_PAIR": {
            "equity_range": [25.0, 45.0],
            "description": "Third highest board card paired - weak hand",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak"
        },
        
        "BOTTOM_PAIR": {
            "equity_range": [20.0, 40.0],
            "description": "Lowest board card paired - weak hand, often behind",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak"
        },
        
        "OESD": {
            "equity_range": [30.0, 50.0],
            "description": "Open-ended straight draw - 8 outs, good drawing hand",
            "recommended_action": "CALL",
            "strength": "draw"
        },
        
        "FLUSH_DRAW": {
            "equity_range": [30.0, 50.0],
            "description": "Four cards to a flush - 9 outs, strong drawing hand",
            "recommended_action": "CALL",
            "strength": "draw"
        },
        
        "COMBO_DRAW": {
            "equity_range": [45.0, 65.0],
            "description": "Flush draw + straight draw - 12-15 outs, very strong draw",
            "recommended_action": "BET_60_POT",
            "strength": "strong"
        },
        
        "GUTSHOT": {
            "equity_range": [15.0, 35.0],
            "description": "Inside straight draw - 4 outs, weak drawing hand",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak_draw"
        },
        
        "BACKDOOR_FLUSH_DRAW": {
            "equity_range": [5.0, 15.0],
            "description": "Need two more cards for flush - very weak draw",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak_draw"
        },
        
        "BACKDOOR_STRAIGHT_DRAW": {
            "equity_range": [5.0, 15.0],
            "description": "Need two more cards for straight - very weak draw",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak_draw"
        },
        
        "OVERCARDS": {
            "equity_range": [20.0, 40.0],
            "description": "Both hole cards higher than all board cards - 6 outs if you hit",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak"
        },
        
        "ACE_HIGH": {
            "equity_range": [15.0, 35.0],
            "description": "No pair, but holding an Ace - weak hand, bluff catcher",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak"
        },
        
        "HIGH_CARD": {
            "equity_range": [10.0, 30.0],
            "description": "No pair, no draw - very weak hand",
            "recommended_action": "FOLD",
            "strength": "weak"
        },
        
        "POCKET_PAIR_UNDER_BOARD": {
            "equity_range": [25.0, 45.0],
            "description": "Pocket pair lower than all board cards - marginal hand",
            "recommended_action": "CHECK_FOLD",
            "strength": "weak"
        },
        
        "MIDDLE_PAIR": {
            "equity_range": [30.0, 50.0],
            "description": "Middle board card paired - marginal hand",
            "recommended_action": "CHECK_CALL",
            "strength": "medium"
        },
        
        "TOP_TWO_PAIR": {
            "equity_range": [70.0, 90.0],
            "description": "Top two board cards paired - very strong hand",
            "recommended_action": "BET_75_POT",
            "strength": "very_strong"
        },
        
        "BOTTOM_TWO_PAIR": {
            "equity_range": [50.0, 70.0],
            "description": "Bottom two board cards paired - good but vulnerable",
            "recommended_action": "BET_40_POT",
            "strength": "good"
        },
        
        "NUT_FLUSH_DRAW": {
            "equity_range": [35.0, 55.0],
            "description": "Flush draw with Ace - 9 outs to best possible flush",
            "recommended_action": "CALL",
            "strength": "draw"
        },
        
        "WEAK_FLUSH_DRAW": {
            "equity_range": [25.0, 45.0],
            "description": "Flush draw with low cards - 9 outs but may not be best flush",
            "recommended_action": "CHECK_CALL",
            "strength": "weak_draw"
        },
        
        "STRAIGHT_DRAW_GUTSHOT_PLUS_OVERCARD": {
            "equity_range": [25.0, 45.0],
            "description": "Gutshot plus overcards - 7-10 outs, decent draw",
            "recommended_action": "CALL",
            "strength": "draw"
        },
        
        "PAIR_PLUS_FLUSH_DRAW": {
            "equity_range": [50.0, 70.0],
            "description": "Made pair with flush draw - strong hand with outs",
            "recommended_action": "BET_60_POT",
            "strength": "strong"
        },
        
        "PAIR_PLUS_STRAIGHT_DRAW": {
            "equity_range": [45.0, 65.0],
            "description": "Made pair with straight draw - good hand with outs",
            "recommended_action": "BET_50_POT",
            "strength": "good"
        }
    }
    
    return postflop_equity


def main():
    """Generate and save postflop equity data to JSON file."""
    
    # Create databases directory if it doesn't exist
    db_dir = Path("databases")
    db_dir.mkdir(exist_ok=True)
    
    # Generate postflop equity data
    print("Generating postflop equity ranges and recommendations...")
    postflop_equity = generate_postflop_equity()
    
    # Save to JSON file
    output_path = db_dir / "postflop_equity.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(postflop_equity, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Successfully created {output_path}")
    print(f"✓ Total hand categories: {len(postflop_equity)}")
    
    # Print summary by strength
    strength_counts = {}
    for category, data in postflop_equity.items():
        strength = data['strength']
        strength_counts[strength] = strength_counts.get(strength, 0) + 1
    
    print("\nHand categories by strength:")
    for strength in ["nuts", "very_strong", "strong", "good", "medium", "draw", "weak_draw", "weak"]:
        count = strength_counts.get(strength, 0)
        if count > 0:
            print(f"  {strength:12s}: {count:2d} categories")
    
    # Print action summary
    action_counts = {}
    for category, data in postflop_equity.items():
        action = data['recommended_action']
        action_counts[action] = action_counts.get(action, 0) + 1
    
    print("\nRecommended actions distribution:")
    for action, count in sorted(action_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {action:20s}: {count:2d} categories")


if __name__ == "__main__":
    main()
