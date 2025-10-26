#!/usr/bin/env python3
"""
Generate preflop_ranges.json with GTO opening ranges for 6-max Texas Hold'em.
Includes standard ranges for each position with opening, 3-betting, and defending ranges.
"""

import json
from pathlib import Path


def calculate_range_stats(hands):
    """Calculate percentage and hand count for a given range."""
    hand_count = len(hands)
    # 169 total possible starting hands in Texas Hold'em
    percentage = round((hand_count / 169) * 100, 1)
    return percentage, hand_count


def generate_preflop_ranges():
    """
    Generate GTO preflop ranges for 6-max Texas Hold'em.
    Based on modern solver outputs and GTO strategy.
    """
    
    ranges = {}
    
    # UTG (Under the Gun) - Tightest opening range
    utg_range = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88",
        "AKs", "AQs", "AJs", "ATs", "A5s",
        "KQs", "KJs", "KTs",
        "QJs", "QTs",
        "JTs",
        "AKo", "AQo"
    ]
    percentage, hand_count = calculate_range_stats(utg_range)
    ranges["UTG"] = {
        "description": "Under the Gun - first to act, tightest opening range",
        "opening_range": sorted(utg_range),
        "percentage": percentage,
        "hand_count": hand_count
    }
    
    # UTG+1 (Under the Gun + 1) - Slightly wider than UTG
    utg1_range = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A5s", "A4s",
        "KQs", "KJs", "KTs",
        "QJs", "QTs", "Q9s",
        "JTs", "J9s",
        "T9s",
        "98s",
        "AKo", "AQo", "AJo"
    ]
    percentage, hand_count = calculate_range_stats(utg1_range)
    ranges["UTG+1"] = {
        "description": "Under the Gun + 1 - second position, slightly wider than UTG",
        "opening_range": sorted(utg1_range),
        "percentage": percentage,
        "hand_count": hand_count
    }
    
    # MP (Middle Position) - Moderate opening range
    mp_range = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s",
        "QJs", "QTs", "Q9s",
        "JTs", "J9s", "J8s",
        "T9s", "T8s",
        "98s", "97s",
        "87s",
        "76s",
        "AKo", "AQo", "AJo", "ATo"
    ]
    percentage, hand_count = calculate_range_stats(mp_range)
    ranges["MP"] = {
        "description": "Middle Position - moderate opening range",
        "opening_range": sorted(mp_range),
        "percentage": percentage,
        "hand_count": hand_count
    }
    
    # CO (Cutoff) - Wide opening range
    co_range = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55", "44", "33", "22",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s", "K8s", "K7s", "K6s", "K5s",
        "QJs", "QTs", "Q9s", "Q8s", "Q7s",
        "JTs", "J9s", "J8s", "J7s",
        "T9s", "T8s", "T7s",
        "98s", "97s", "96s",
        "87s", "86s",
        "76s", "75s",
        "65s",
        "54s",
        "AKo", "AQo", "AJo", "ATo", "A9o", "A8o", "A7o", "A5o",
        "KQo", "KJo", "KTo"
    ]
    percentage, hand_count = calculate_range_stats(co_range)
    ranges["CO"] = {
        "description": "Cutoff - wide opening range, one off the button",
        "opening_range": sorted(co_range),
        "percentage": percentage,
        "hand_count": hand_count
    }
    
    # BTN (Button) - Widest opening range
    btn_range = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55", "44", "33", "22",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s", "K8s", "K7s", "K6s", "K5s", "K4s", "K3s", "K2s",
        "QJs", "QTs", "Q9s", "Q8s", "Q7s", "Q6s", "Q5s", "Q4s",
        "JTs", "J9s", "J8s", "J7s", "J6s", "J5s",
        "T9s", "T8s", "T7s", "T6s",
        "98s", "97s", "96s", "95s",
        "87s", "86s", "85s",
        "76s", "75s", "74s",
        "65s", "64s",
        "54s", "53s",
        "43s",
        "AKo", "AQo", "AJo", "ATo", "A9o", "A8o", "A7o", "A6o", "A5o", "A4o", "A3o", "A2o",
        "KQo", "KJo", "KTo", "K9o", "K8o", "K7o",
        "QJo", "QTo", "Q9o",
        "JTo", "J9o",
        "T9o", "T8o",
        "98o",
        "87o"
    ]
    percentage, hand_count = calculate_range_stats(btn_range)
    ranges["BTN"] = {
        "description": "Button - widest opening range, best position",
        "opening_range": sorted(btn_range),
        "percentage": percentage,
        "hand_count": hand_count
    }
    
    # SB (Small Blind) - Complex ranges
    sb_vs_fold = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55", "44", "33", "22",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s", "K8s", "K7s", "K6s", "K5s", "K4s", "K3s",
        "QJs", "QTs", "Q9s", "Q8s", "Q7s", "Q6s", "Q5s",
        "JTs", "J9s", "J8s", "J7s", "J6s",
        "T9s", "T8s", "T7s", "T6s",
        "98s", "97s", "96s", "95s",
        "87s", "86s", "85s",
        "76s", "75s", "74s",
        "65s", "64s",
        "54s", "53s",
        "43s",
        "AKo", "AQo", "AJo", "ATo", "A9o", "A8o", "A7o", "A6o", "A5o", "A4o", "A3o",
        "KQo", "KJo", "KTo", "K9o", "K8o", "K7o", "K6o",
        "QJo", "QTo", "Q9o", "Q8o",
        "JTo", "J9o", "J8o",
        "T9o", "T8o",
        "98o", "97o",
        "87o"
    ]
    
    sb_vs_limp = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s",
        "KQs", "KJs", "KTs", "K9s",
        "QJs", "QTs", "Q9s",
        "JTs", "J9s",
        "T9s",
        "98s",
        "87s",
        "76s",
        "AKo", "AQo", "AJo", "ATo", "A9o"
    ]
    
    percentage_fold, hand_count_fold = calculate_range_stats(sb_vs_fold)
    percentage_limp, hand_count_limp = calculate_range_stats(sb_vs_limp)
    
    ranges["SB"] = {
        "description": "Small Blind - complex ranges depending on action",
        "vs_fold": {
            "description": "SB opening range when action folds to SB",
            "opening_range": sorted(sb_vs_fold),
            "percentage": percentage_fold,
            "hand_count": hand_count_fold
        },
        "vs_limp": {
            "description": "SB raising range vs limper",
            "opening_range": sorted(sb_vs_limp),
            "percentage": percentage_limp,
            "hand_count": hand_count_limp
        }
    }
    
    # BB (Big Blind) - Defending ranges vs Button
    bb_calling_vs_btn = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55", "44", "33", "22",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s", "K8s", "K7s", "K6s", "K5s", "K4s",
        "QJs", "QTs", "Q9s", "Q8s", "Q7s", "Q6s", "Q5s",
        "JTs", "J9s", "J8s", "J7s", "J6s",
        "T9s", "T8s", "T7s", "T6s",
        "98s", "97s", "96s", "95s",
        "87s", "86s", "85s", "84s",
        "76s", "75s", "74s",
        "65s", "64s", "63s",
        "54s", "53s", "52s",
        "43s", "42s",
        "32s",
        "AKo", "AQo", "AJo", "ATo", "A9o", "A8o", "A7o", "A6o", "A5o", "A4o",
        "KQo", "KJo", "KTo", "K9o", "K8o", "K7o",
        "QJo", "QTo", "Q9o", "Q8o",
        "JTo", "J9o", "J8o",
        "T9o", "T8o",
        "98o", "97o",
        "87o", "86o",
        "76o"
    ]
    
    bb_3bet_vs_btn = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s",
        "QJs", "QTs", "Q9s",
        "JTs", "J9s",
        "T9s",
        "98s",
        "87s",
        "76s",
        "65s",
        "54s",
        "AKo", "AQo", "AJo", "ATo", "A9o"
    ]
    
    bb_vs_fold = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55", "44", "33", "22",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s", "A4s", "A3s", "A2s",
        "KQs", "KJs", "KTs", "K9s", "K8s", "K7s", "K6s",
        "QJs", "QTs", "Q9s", "Q8s",
        "JTs", "J9s", "J8s",
        "T9s", "T8s",
        "98s", "97s",
        "87s", "86s",
        "76s", "75s",
        "65s",
        "54s",
        "AKo", "AQo", "AJo", "ATo", "A9o", "A8o",
        "KQo", "KJo", "KTo"
    ]
    
    bb_vs_limp = [
        "AA", "KK", "QQ", "JJ", "TT", "99", "88", "77", "66", "55",
        "AKs", "AQs", "AJs", "ATs", "A9s", "A8s", "A7s", "A6s", "A5s",
        "KQs", "KJs", "KTs", "K9s",
        "QJs", "QTs", "Q9s",
        "JTs", "J9s",
        "T9s",
        "98s",
        "87s",
        "76s",
        "AKo", "AQo", "AJo", "ATo", "A9o"
    ]
    
    percentage_call, hand_count_call = calculate_range_stats(bb_calling_vs_btn)
    percentage_3bet, hand_count_3bet = calculate_range_stats(bb_3bet_vs_btn)
    percentage_fold, hand_count_fold = calculate_range_stats(bb_vs_fold)
    percentage_limp, hand_count_limp = calculate_range_stats(bb_vs_limp)
    
    ranges["BB"] = {
        "description": "Big Blind - defending and opening ranges",
        "vs_fold": {
            "description": "BB opening range when action folds to BB (rare in 6-max)",
            "opening_range": sorted(bb_vs_fold),
            "percentage": percentage_fold,
            "hand_count": hand_count_fold
        },
        "vs_limp": {
            "description": "BB raising range vs limper",
            "opening_range": sorted(bb_vs_limp),
            "percentage": percentage_limp,
            "hand_count": hand_count_limp
        },
        "calling_range_vs_BTN": {
            "description": "BB calling range vs Button open raise",
            "opening_range": sorted(bb_calling_vs_btn),
            "percentage": percentage_call,
            "hand_count": hand_count_call
        },
        "3bet_range": {
            "description": "BB 3-betting range vs Button open raise",
            "opening_range": sorted(bb_3bet_vs_btn),
            "percentage": percentage_3bet,
            "hand_count": hand_count_3bet
        }
    }
    
    return ranges


def main():
    """Generate and save preflop ranges to JSON file."""
    
    # Create databases directory if it doesn't exist
    db_dir = Path("databases")
    db_dir.mkdir(exist_ok=True)
    
    # Generate preflop ranges
    print("Generating GTO preflop ranges for 6-max Texas Hold'em...")
    preflop_ranges = generate_preflop_ranges()
    
    # Save to JSON file
    output_path = db_dir / "preflop_ranges.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(preflop_ranges, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Successfully created {output_path}")
    print(f"✓ Format: 6-max Texas Hold'em GTO ranges")
    print(f"✓ Total positions: {len(preflop_ranges)}")
    
    # Print summary for each position
    print("\nOpening range summary:")
    for position in ["UTG", "UTG+1", "MP", "CO", "BTN"]:
        data = preflop_ranges[position]
        print(f"  {position:6s}: {data['hand_count']:3d} hands ({data['percentage']:5.1f}%)")
    
    print("\nBlind ranges:")
    sb_data = preflop_ranges["SB"]["vs_fold"]
    print(f"  SB vs fold: {sb_data['hand_count']:3d} hands ({sb_data['percentage']:5.1f}%)")
    
    bb_call = preflop_ranges["BB"]["calling_range_vs_BTN"]
    bb_3bet = preflop_ranges["BB"]["3bet_range"]
    print(f"  BB call vs BTN: {bb_call['hand_count']:3d} hands ({bb_call['percentage']:5.1f}%)")
    print(f"  BB 3bet vs BTN: {bb_3bet['hand_count']:3d} hands ({bb_3bet['percentage']:5.1f}%)")


if __name__ == "__main__":
    main()
