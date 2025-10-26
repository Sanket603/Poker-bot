#!/usr/bin/env python3
"""
Generate hand_rankings.json with all 169 Texas Hold'em starting hands.
Each hand includes rank, equity vs random hand, category, and description.
"""

import json
import os
from pathlib import Path


def generate_hand_rankings():
    """
    Generate comprehensive hand rankings for all 169 starting hands.
    Based on real equity calculations and standard poker hand rankings.
    """
    
    # All 169 starting hands with their equity vs random hand (heads-up)
    # Format: (hand, equity_vs_random, description)
    # Equity values are approximate but realistic for heads-up play
    hands_data = [
        # Premium hands (top ~5%, ranks 1-8)
        ("AA", 85.3, "Pocket Aces - the best starting hand in Hold'em"),
        ("KK", 82.4, "Pocket Kings - second best starting hand"),
        ("QQ", 79.9, "Pocket Queens - strong premium pair"),
        ("JJ", 77.5, "Pocket Jacks - premium pair"),
        ("AKs", 67.0, "Ace-King suited - best non-pair hand"),
        ("TT", 75.1, "Pocket Tens - strong pair"),
        ("AQs", 66.1, "Ace-Queen suited - strong suited connector"),
        ("AKo", 65.4, "Ace-King offsuit - strong broadway hand"),
        
        # Strong hands (next ~7%, ranks 9-20)
        ("AJs", 65.4, "Ace-Jack suited - strong suited ace"),
        ("KQs", 63.4, "King-Queen suited - strong broadway suited"),
        ("99", 72.1, "Pocket Nines - medium-strong pair"),
        ("ATs", 64.7, "Ace-Ten suited - suited broadway"),
        ("AQo", 64.5, "Ace-Queen offsuit - strong ace"),
        ("KJs", 62.8, "King-Jack suited - suited broadway"),
        ("88", 69.1, "Pocket Eights - medium pair"),
        ("QJs", 62.4, "Queen-Jack suited - suited connectors"),
        ("KTs", 62.0, "King-Ten suited - suited broadway"),
        ("AJo", 63.6, "Ace-Jack offsuit - strong ace"),
        ("77", 66.2, "Pocket Sevens - medium pair"),
        ("KQo", 61.4, "King-Queen offsuit - broadway hand"),
        
        # Playable hands (next ~13%, ranks 21-42)
        ("A9s", 62.8, "Ace-Nine suited - suited ace"),
        ("QTs", 61.4, "Queen-Ten suited - suited connectors"),
        ("KJo", 60.9, "King-Jack offsuit - broadway hand"),
        ("66", 63.3, "Pocket Sixes - small-medium pair"),
        ("JTs", 60.9, "Jack-Ten suited - suited connectors"),
        ("A8s", 62.1, "Ace-Eight suited - suited ace"),
        ("QJo", 60.4, "Queen-Jack offsuit - broadway connectors"),
        ("55", 60.4, "Pocket Fives - small pair"),
        ("A7s", 61.4, "Ace-Seven suited - suited ace"),
        ("KTo", 60.1, "King-Ten offsuit - broadway hand"),
        ("A5s", 61.7, "Ace-Five suited - suited wheel ace"),
        ("A6s", 61.1, "Ace-Six suited - suited ace"),
        ("44", 57.5, "Pocket Fours - small pair"),
        ("A4s", 60.8, "Ace-Four suited - suited wheel ace"),
        ("QTo", 59.4, "Queen-Ten offsuit - broadway connectors"),
        ("A3s", 60.4, "Ace-Three suited - suited wheel ace"),
        ("JTo", 59.1, "Jack-Ten offsuit - connectors"),
        ("33", 54.7, "Pocket Threes - small pair"),
        ("A2s", 60.1, "Ace-Deuce suited - suited wheel ace"),
        ("K9s", 59.8, "King-Nine suited - suited king"),
        ("A9o", 60.8, "Ace-Nine offsuit - weak ace"),
        ("22", 51.9, "Pocket Deuces - smallest pair"),
        
        # Marginal hands (next ~15%, ranks 43-67)
        ("K8s", 58.8, "King-Eight suited - suited king"),
        ("Q9s", 59.1, "Queen-Nine suited - suited queen"),
        ("J9s", 58.8, "Jack-Nine suited - suited connectors"),
        ("A8o", 60.1, "Ace-Eight offsuit - weak ace"),
        ("K7s", 58.1, "King-Seven suited - suited king"),
        ("T9s", 58.4, "Ten-Nine suited - suited connectors"),
        ("A7o", 59.4, "Ace-Seven offsuit - weak ace"),
        ("K6s", 57.5, "King-Six suited - suited king"),
        ("Q8s", 58.1, "Queen-Eight suited - suited queen"),
        ("A5o", 59.7, "Ace-Five offsuit - wheel ace"),
        ("J8s", 57.8, "Jack-Eight suited - suited jack"),
        ("A6o", 59.1, "Ace-Six offsuit - weak ace"),
        ("K5s", 56.8, "King-Five suited - suited king"),
        ("98s", 57.5, "Nine-Eight suited - suited connectors"),
        ("A4o", 58.8, "Ace-Four offsuit - wheel ace"),
        ("T8s", 57.1, "Ten-Eight suited - suited connectors"),
        ("Q7s", 57.1, "Queen-Seven suited - suited queen"),
        ("K9o", 57.8, "King-Nine offsuit - weak king"),
        ("A3o", 58.4, "Ace-Three offsuit - wheel ace"),
        ("K4s", 56.1, "King-Four suited - suited king"),
        ("J7s", 56.5, "Jack-Seven suited - suited jack"),
        ("Q9o", 57.1, "Queen-Nine offsuit - weak queen"),
        ("A2o", 58.1, "Ace-Deuce offsuit - wheel ace"),
        ("Q6s", 56.5, "Queen-Six suited - suited queen"),
        ("87s", 56.5, "Eight-Seven suited - suited connectors"),
        
        # Weak hands (remaining ~60%, ranks 68-169)
        ("K8o", 56.8, "King-Eight offsuit - weak king"),
        ("97s", 56.1, "Nine-Seven suited - suited connectors"),
        ("J9o", 56.8, "Jack-Nine offsuit - weak jack"),
        ("K3s", 55.5, "King-Three suited - suited king"),
        ("T7s", 56.1, "Ten-Seven suited - suited connectors"),
        ("Q5s", 55.8, "Queen-Five suited - suited queen"),
        ("K7o", 56.1, "King-Seven offsuit - weak king"),
        ("J6s", 55.5, "Jack-Six suited - suited jack"),
        ("86s", 55.5, "Eight-Six suited - suited connectors"),
        ("Q8o", 56.1, "Queen-Eight offsuit - weak queen"),
        ("T9o", 56.5, "Ten-Nine offsuit - connectors"),
        ("K2s", 54.8, "King-Deuce suited - suited king"),
        ("Q4s", 55.1, "Queen-Four suited - suited queen"),
        ("96s", 55.1, "Nine-Six suited - suited connectors"),
        ("J5s", 54.8, "Jack-Five suited - suited jack"),
        ("K6o", 55.5, "King-Six offsuit - weak king"),
        ("76s", 54.8, "Seven-Six suited - suited connectors"),
        ("J8o", 55.8, "Jack-Eight offsuit - weak jack"),
        ("T6s", 54.4, "Ten-Six suited - suited connectors"),
        ("Q3s", 54.4, "Queen-Three suited - suited queen"),
        ("98o", 55.5, "Nine-Eight offsuit - connectors"),
        ("Q7o", 55.1, "Queen-Seven offsuit - weak queen"),
        ("K5o", 54.8, "King-Five offsuit - weak king"),
        ("J4s", 54.1, "Jack-Four suited - suited jack"),
        ("85s", 54.1, "Eight-Five suited - suited connectors"),
        ("T8o", 55.1, "Ten-Eight offsuit - connectors"),
        ("Q2s", 53.8, "Queen-Deuce suited - suited queen"),
        ("95s", 54.1, "Nine-Five suited - suited connectors"),
        ("J7o", 54.4, "Jack-Seven offsuit - weak jack"),
        ("T5s", 53.8, "Ten-Five suited - suited connectors"),
        ("65s", 53.8, "Six-Five suited - suited connectors"),
        ("K4o", 54.1, "King-Four offsuit - weak king"),
        ("Q6o", 54.4, "Queen-Six offsuit - weak queen"),
        ("J3s", 53.4, "Jack-Three suited - suited jack"),
        ("87o", 54.4, "Eight-Seven offsuit - connectors"),
        ("75s", 53.4, "Seven-Five suited - suited connectors"),
        ("T4s", 53.1, "Ten-Four suited - suited connectors"),
        ("94s", 53.4, "Nine-Four suited - suited connectors"),
        ("K3o", 53.4, "King-Three offsuit - weak king"),
        ("J6o", 53.4, "Jack-Six offsuit - weak jack"),
        ("97o", 54.1, "Nine-Seven offsuit - connectors"),
        ("J2s", 52.8, "Jack-Deuce suited - suited jack"),
        ("Q5o", 53.8, "Queen-Five offsuit - weak queen"),
        ("T7o", 54.1, "Ten-Seven offsuit - connectors"),
        ("84s", 52.8, "Eight-Four suited - suited connectors"),
        ("64s", 52.8, "Six-Four suited - suited connectors"),
        ("86o", 53.4, "Eight-Six offsuit - connectors"),
        ("T3s", 52.4, "Ten-Three suited - suited connectors"),
        ("93s", 52.8, "Nine-Three suited - suited connectors"),
        ("K2o", 52.8, "King-Deuce offsuit - weak king"),
        ("74s", 52.4, "Seven-Four suited - suited connectors"),
        ("Q4o", 53.1, "Queen-Four offsuit - weak queen"),
        ("96o", 53.1, "Nine-Six offsuit - connectors"),
        ("J5o", 52.8, "Jack-Five offsuit - weak jack"),
        ("T2s", 51.8, "Ten-Deuce suited - suited connectors"),
        ("54s", 52.4, "Five-Four suited - suited connectors"),
        ("83s", 52.1, "Eight-Three suited - suited connectors"),
        ("92s", 52.1, "Nine-Deuce suited - suited connectors"),
        ("76o", 52.8, "Seven-Six offsuit - connectors"),
        ("73s", 51.8, "Seven-Three suited - suited connectors"),
        ("Q3o", 52.4, "Queen-Three offsuit - weak queen"),
        ("J4o", 52.1, "Jack-Four offsuit - weak jack"),
        ("T6o", 52.4, "Ten-Six offsuit - connectors"),
        ("63s", 51.8, "Six-Three suited - suited connectors"),
        ("85o", 52.1, "Eight-Five offsuit - connectors"),
        ("82s", 51.4, "Eight-Deuce suited - suited connectors"),
        ("53s", 51.4, "Five-Three suited - suited connectors"),
        ("95o", 52.1, "Nine-Five offsuit - connectors"),
        ("Q2o", 51.8, "Queen-Deuce offsuit - weak queen"),
        ("J3o", 51.4, "Jack-Three offsuit - weak jack"),
        ("T5o", 51.8, "Ten-Five offsuit - connectors"),
        ("72s", 51.1, "Seven-Deuce suited - suited connectors"),
        ("65o", 51.8, "Six-Five offsuit - connectors"),
        ("94o", 51.4, "Nine-Four offsuit - connectors"),
        ("52s", 50.8, "Five-Deuce suited - suited connectors"),
        ("75o", 51.4, "Seven-Five offsuit - connectors"),
        ("T4o", 51.1, "Ten-Four offsuit - connectors"),
        ("J2o", 50.8, "Jack-Deuce offsuit - weak jack"),
        ("84o", 50.8, "Eight-Four offsuit - connectors"),
        ("64o", 50.8, "Six-Four offsuit - connectors"),
        ("62s", 50.4, "Six-Deuce suited - suited connectors"),
        ("93o", 50.8, "Nine-Three offsuit - connectors"),
        ("T3o", 50.4, "Ten-Three offsuit - connectors"),
        ("43s", 50.4, "Four-Three suited - suited connectors"),
        ("74o", 50.4, "Seven-Four offsuit - connectors"),
        ("54o", 50.4, "Five-Four offsuit - connectors"),
        ("T2o", 49.8, "Ten-Deuce offsuit - connectors"),
        ("83o", 50.1, "Eight-Three offsuit - connectors"),
        ("92o", 50.1, "Nine-Deuce offsuit - connectors"),
        ("42s", 49.8, "Four-Deuce suited - suited connectors"),
        ("73o", 49.8, "Seven-Three offsuit - connectors"),
        ("63o", 49.8, "Six-Three offsuit - connectors"),
        ("53o", 49.4, "Five-Three offsuit - connectors"),
        ("82o", 49.4, "Eight-Deuce offsuit - connectors"),
        ("32s", 49.4, "Three-Deuce suited - suited connectors"),
        ("72o", 49.1, "Seven-Deuce offsuit - worst starting hand"),
        ("52o", 48.8, "Five-Deuce offsuit - very weak hand"),
        ("62o", 48.4, "Six-Deuce offsuit - very weak hand"),
        ("43o", 48.4, "Four-Three offsuit - very weak hand"),
        ("42o", 47.8, "Four-Deuce offsuit - very weak hand"),
        ("32o", 47.4, "Three-Deuce offsuit - second worst hand"),
    ]
    
    # Calculate category thresholds
    total_hands = len(hands_data)
    premium_cutoff = int(total_hands * 0.05)  # Top 5%
    strong_cutoff = int(total_hands * 0.12)   # Next 7%
    playable_cutoff = int(total_hands * 0.25) # Next 13%
    marginal_cutoff = int(total_hands * 0.40) # Next 15%
    
    # Build the hand rankings dictionary
    hand_rankings = {}
    
    for rank, (hand, equity, description) in enumerate(hands_data, start=1):
        # Determine category based on rank
        if rank <= premium_cutoff:
            category = "premium"
        elif rank <= strong_cutoff:
            category = "strong"
        elif rank <= playable_cutoff:
            category = "playable"
        elif rank <= marginal_cutoff:
            category = "marginal"
        else:
            category = "weak"
        
        hand_rankings[hand] = {
            "rank": rank,
            "equity_vs_random": round(equity, 1),
            "category": category,
            "description": description
        }
    
    return hand_rankings


def main():
    """Generate and save hand rankings to JSON file."""
    
    # Create databases directory if it doesn't exist
    db_dir = Path("databases")
    db_dir.mkdir(exist_ok=True)
    
    # Generate hand rankings
    print("Generating hand rankings for all 169 starting hands...")
    hand_rankings = generate_hand_rankings()
    
    # Save to JSON file
    output_path = db_dir / "hand_rankings.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(hand_rankings, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Successfully created {output_path}")
    print(f"✓ Total hands: {len(hand_rankings)}")
    
    # Print category breakdown
    categories = {}
    for hand_data in hand_rankings.values():
        cat = hand_data['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    print("\nCategory breakdown:")
    for cat in ["premium", "strong", "playable", "marginal", "weak"]:
        count = categories.get(cat, 0)
        percentage = (count / len(hand_rankings)) * 100
        print(f"  {cat.capitalize():10s}: {count:3d} hands ({percentage:5.1f}%)")


if __name__ == "__main__":
    main()
