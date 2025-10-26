#!/usr/bin/env python3
"""
Generate pot_odds.json with pot odds reference table and common draw equity calculations.
Provides quick lookup for pot odds and drawing hand probabilities.
"""

import json
from pathlib import Path


def calculate_required_equity(pot_odds_ratio):
    """
    Calculate required equity percentage from pot odds ratio.
    Formula: required_equity = (bet / (pot + bet)) * 100
    For ratio X:1, required_equity = 1 / (X + 1) * 100
    """
    return round((1 / (pot_odds_ratio + 1)) * 100, 1)


def calculate_draw_equity(outs, cards_remaining):
    """
    Calculate equity percentage for a draw.
    Simple approximation: (outs / cards_remaining) * 100
    """
    return round((outs / cards_remaining) * 100, 1)


def calculate_flop_to_river_equity(outs):
    """
    Calculate equity from flop to river (2 cards to come).
    More accurate formula accounting for both turn and river.
    """
    # Probability of NOT hitting on turn
    miss_turn = (47 - outs) / 47
    # Probability of NOT hitting on river
    miss_river = (46 - outs) / 46
    # Probability of missing both
    miss_both = miss_turn * miss_river
    # Probability of hitting at least once
    hit_probability = 1 - miss_both
    return round(hit_probability * 100, 1)


def calculate_turn_to_river_equity(outs):
    """
    Calculate equity from turn to river (1 card to come).
    """
    return round((outs / 46) * 100, 1)


def generate_pot_odds_data():
    """
    Generate comprehensive pot odds reference data.
    """
    
    pot_odds_data = {
        "pot_odds_table": {},
        "common_draws": {}
    }
    
    # Generate pot odds table for common ratios
    pot_odds_ratios = [
        (1, "1:1", "Call $100 into $100 pot"),
        (1.5, "1.5:1", "Call $100 into $150 pot"),
        (2, "2:1", "Call $50 into $100 pot"),
        (2.5, "2.5:1", "Call $40 into $100 pot"),
        (3, "3:1", "Call $33 into $100 pot"),
        (3.5, "3.5:1", "Call $30 into $105 pot"),
        (4, "4:1", "Call $25 into $100 pot"),
        (4.5, "4.5:1", "Call $22 into $100 pot"),
        (5, "5:1", "Call $20 into $100 pot"),
        (6, "6:1", "Call $17 into $100 pot"),
        (7, "7:1", "Call $14 into $100 pot"),
        (8, "8:1", "Call $12.50 into $100 pot"),
        (9, "9:1", "Call $11 into $100 pot"),
        (10, "10:1", "Call $10 into $100 pot"),
        (0.5, "1:2", "Call $200 into $100 pot (getting bad odds)"),
        (0.67, "2:3", "Call $150 into $100 pot"),
        (0.75, "3:4", "Call $133 into $100 pot"),
    ]
    
    for ratio_value, ratio_str, example in pot_odds_ratios:
        required_eq = calculate_required_equity(ratio_value)
        key = ratio_str.replace(":", "_to_")
        
        pot_odds_data["pot_odds_table"][key] = {
            "ratio": ratio_str,
            "required_equity": required_eq,
            "example": example
        }
    
    # Generate common draws equity data
    draws = [
        ("flush_draw", 9, "Four cards to a flush - need one more of that suit"),
        ("oesd", 8, "Open-ended straight draw - can complete on either end"),
        ("gutshot", 4, "Inside straight draw - need one specific rank"),
        ("two_overcards", 6, "Two hole cards higher than board - need to pair one"),
        ("set_to_full_house", 7, "Have a set, drawing to full house or quads"),
        ("pair_to_two_pair_or_trips", 5, "Have one pair, drawing to improve"),
        ("backdoor_flush_draw", 1, "Three to a flush on flop - very weak draw"),
        ("combo_draw_flush_oesd", 15, "Flush draw + open-ended straight draw"),
        ("flush_draw_plus_pair", 12, "Flush draw with made pair - strong hand"),
        ("oesd_plus_overcard", 11, "Straight draw plus one overcard"),
        ("gutshot_plus_two_overcards", 10, "Inside straight draw plus two overcards"),
        ("gutshot_plus_overcard", 7, "Inside straight draw plus one overcard"),
        ("one_overcard", 3, "One card higher than board - weak draw"),
        ("pocket_pair_to_set", 2, "Pocket pair hoping to hit a set"),
        ("two_pair_to_full_house", 4, "Two pair drawing to full house"),
        ("trips_to_full_house_or_quads", 7, "Three of a kind drawing to improve"),
    ]
    
    for draw_name, outs, description in draws:
        flop_to_river = calculate_flop_to_river_equity(outs)
        turn_to_river = calculate_turn_to_river_equity(outs)
        
        pot_odds_data["common_draws"][draw_name] = {
            "outs": outs,
            "flop_to_river": flop_to_river,
            "turn_to_river": turn_to_river,
            "description": description
        }
    
    return pot_odds_data


def main():
    """Generate and save pot odds data to JSON file."""
    
    # Create databases directory if it doesn't exist
    db_dir = Path("databases")
    db_dir.mkdir(exist_ok=True)
    
    # Generate pot odds data
    print("Generating pot odds reference table and draw equity calculations...")
    pot_odds_data = generate_pot_odds_data()
    
    # Save to JSON file
    output_path = db_dir / "pot_odds.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(pot_odds_data, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Successfully created {output_path}")
    print(f"✓ Pot odds ratios: {len(pot_odds_data['pot_odds_table'])}")
    print(f"✓ Common draws: {len(pot_odds_data['common_draws'])}")
    
    # Print some examples
    print("\nSample pot odds:")
    for key in ["2_to_1", "3_to_1", "4_to_1"]:
        data = pot_odds_data["pot_odds_table"][key]
        print(f"  {data['ratio']:6s} = {data['required_equity']:5.1f}% equity needed")
    
    print("\nSample draw equities (flop to river):")
    for draw in ["flush_draw", "oesd", "gutshot", "two_overcards"]:
        data = pot_odds_data["common_draws"][draw]
        print(f"  {draw:20s}: {data['outs']:2d} outs = {data['flop_to_river']:5.1f}%")


if __name__ == "__main__":
    main()
