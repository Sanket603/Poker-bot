# Poker JARVIS

Real-time poker advisor bot for pokernow.club that analyzes cards, opponent actions, ranges, and provides instant strategic recommendations.

## Quick Start

### Running Python Scripts

Due to multiple Python installations on your system, use one of these methods:

**Option 1: Use the run script (Recommended)**
```powershell
.\run.ps1 modules/test_screen_capture.py
.\run.ps1 scripts/generate_hand_rankings.py
```

**Option 2: Use full Python path**
```powershell
C:\Users\namra\AppData\Local\Programs\Python\Python313\python.exe modules/test_screen_capture.py
```

**Option 3: Use batch file (Windows CMD)**
```cmd
run_test.bat modules/test_screen_capture.py
```

## Project Structure

```
Pokkkker/
├── docs/
│   └── project_plan.md          # Complete project documentation
├── databases/                    # Precomputed poker data
│   ├── hand_rankings.json       # 169 starting hands with equity
│   ├── preflop_ranges.json      # GTO opening ranges by position
│   ├── postflop_equity.json     # Hand strength categories
│   └── pot_odds.json            # Pot odds and draw equity tables
├── modules/
│   ├── screen_capture.py        # Fast screen capture with mss
│   └── test_screen_capture.py   # Screen capture tests
├── scripts/
│   ├── generate_hand_rankings.py    # Generate hand rankings DB
│   ├── generate_preflop_ranges.py   # Generate GTO ranges DB
│   ├── generate_postflop_equity.py  # Generate postflop equity DB
│   ├── generate_pot_odds.py         # Generate pot odds DB
│   └── test_databases.py            # Test all databases
├── requirements.txt             # Python dependencies
├── run.ps1                      # PowerShell run script
└── run_test.bat                 # Windows batch run script
```

## Setup

### 1. Install Dependencies

```powershell
.\run.ps1 -m pip install -r requirements.txt
```

Or manually:
```powershell
C:\Users\namra\AppData\Local\Programs\Python\Python313\python.exe -m pip install numpy mss opencv-python
```

### 2. Generate Databases

```powershell
.\run.ps1 scripts/generate_hand_rankings.py
.\run.ps1 scripts/generate_preflop_ranges.py
.\run.ps1 scripts/generate_postflop_equity.py
.\run.ps1 scripts/generate_pot_odds.py
```

### 3. Test Databases

```powershell
.\run.ps1 scripts/test_databases.py
```

### 4. Test Screen Capture

```powershell
.\run.ps1 modules/test_screen_capture.py
```

## Features

### Phase 1: Foundation (Complete)
- ✅ Hand rankings database (169 hands)
- ✅ GTO preflop ranges (6-max)
- ✅ Postflop equity tables
- ✅ Pot odds reference
- ✅ Screen capture module

### Phase 2: Vision System (In Progress)
- ⏳ Card detection with YOLOv8
- ⏳ OCR for pot/bet amounts
- ⏳ Game state tracking

### Phase 3-8: Coming Soon
- Game understanding
- Opponent profiling
- Range estimation
- Decision engine
- UI overlay
- Integration & testing

## Core Technologies

- **Python 3.13** - Main language
- **mss** - Fast screen capture
- **NumPy** - Array processing
- **OpenCV** - Computer vision (planned)
- **YOLOv8** - Card detection (planned)
- **PaddleOCR** - Text recognition (planned)

## Development

### Running Tests

```powershell
# Test screen capture
.\run.ps1 modules/test_screen_capture.py

# Test databases
.\run.ps1 scripts/test_databases.py
```

### Creating New Modules

All Python scripts should be run using `.\run.ps1` to ensure the correct Python interpreter is used.

## Troubleshooting

### "No module named 'numpy'" Error

This happens when using the wrong Python interpreter. Always use:
```powershell
.\run.ps1 your_script.py
```

Instead of:
```powershell
python your_script.py  # ❌ Uses wrong Python
```

### Screen Capture Issues

If screen capture fails:
1. Ensure you have screen capture permissions enabled
2. Adjust region coordinates in the test script
3. Check that the poker table is visible on screen

## Documentation

See `docs/project_plan.md` for complete project architecture, development phases, and technical specifications.

## License

Private project - All rights reserved
