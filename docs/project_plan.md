# Poker JARVIS - Project Plan 2025

## 1. Project Overview

**Poker JARVIS** is a real-time poker advisor that watches your online poker game and tells you what to do. Think of it as having a poker expert looking over your shoulder, analyzing everything happening at the table and giving you instant advice. The system captures what's on your screen, recognizes the cards, tracks how opponents play, calculates your chances of winning, and shows recommendations in a small overlay window—all in under 3 seconds.

The project uses AI for card recognition, optical character recognition (OCR) to read numbers on screen, and precomputed poker strategy databases for lightning-fast decisions. Everything is built in modules that work together: one module captures the screen, another detects cards, another tracks opponents, and so on. The result is a helpful assistant that doesn't get in your way while you play.

---

## 2. Core Features

**What JARVIS Does for You:**

- **Watches Your Screen**: Continuously captures screenshots of the poker table to see what's happening
- **Recognizes Cards**: Uses AI (YOLOv8) to identify your cards and community cards with 98%+ accuracy
- **Reads Numbers**: Extracts pot sizes, bet amounts, and chip stacks using OCR technology
- **Tracks Opponents**: Remembers how each player bets—are they aggressive? Do they bluff? Do they fold often?
- **Calculates Your Odds**: Figures out what hands opponents might have and your chances of winning
- **Gives Advice**: Tells you whether to fold, call, or raise with clear reasoning (e.g., "Call: You have 45% equity and only need 33%")
- **Shows Overlay**: Displays recommendations in a small, transparent window that doesn't block your view
- **Keyboard Controls**: Press F1 to hide/show, F2 to refresh, F3 for settings, F4 to pause

---

## 3. Tech Stack

**Technologies We're Using (and Why):**

| What It Does | Technology | Why This Choice |
|--------------|-----------|-----------------|
| **Programming Language** | Python 3.11+ | Easy to learn, great AI libraries, fast development |
| **API Framework** | FastAPI | Modern, fast, makes modules talk to each other easily |
| **Card Recognition** | YOLOv8 + PyTorch | State-of-the-art AI for detecting cards in images |
| **Number Reading** | PaddleOCR | Best free OCR for reading pot sizes and bets |
| **Fast Data Access** | Redis | Super-fast cache for precomputed poker data |
| **User Interface** | PyQt6 or Electron+React | Creates the overlay window you see on screen |
| **Screen Capture** | mss library | Fastest way to take screenshots in Python |
| **Data Storage** | SQLite + JSON files | Stores opponent stats, hand rankings, strategy tables |

**Why Python?** It has the best AI libraries, is beginner-friendly, and lets us build quickly. Everything runs on your local computer—no cloud needed.

---

## 4. Architecture Diagram

**How Information Flows Through JARVIS:**

```
1. SCREEN CAPTURE
   └─> Takes screenshot every 0.5 seconds
        │
        ▼
2. VISION LAYER
   ├─> Card Detection (YOLOv8): "I see Ace of Spades, King of Hearts..."
   └─> OCR (PaddleOCR): "Pot is $150, opponent bet $50..."
        │
        ▼
3. GAME STATE MANAGER
   └─> Tracks: "We're on the flop, 3 players left, I'm in position..."
        │
        ▼
4. ANALYSIS LAYER
   ├─> Opponent Profiler: "Player 2 is aggressive, raises 40% of hands..."
   └─> Range Estimator: "Based on their bet, they probably have..."
        │
        ▼
5. DECISION ENGINE
   └─> Calculates: "You have 45% equity, pot odds are 33%, EV is +$12..."
        │
        ▼
6. OVERLAY UI
   └─> Shows: "CALL - You're ahead of their likely range"
```

**Simple Version**: Screen → See Cards → Understand Game → Analyze Opponents → Calculate Best Move → Show Advice

---

## 5. Module Breakdown

**The Building Blocks of JARVIS:**

### 5.1 Databases (The Brain's Memory)
Pre-stored poker knowledge for instant lookups:
- **Hand Rankings**: Strength of all 169 starting hands (AA is best, 72o is worst)
- **GTO Strategy Tables**: Optimal opening ranges by position (what hands to play from each seat)
- **Equity Tables**: Pre-calculated win percentages for common situations
- **Pot Odds Charts**: Quick reference for bet sizes vs required equity

### 5.2 Screen Capture (The Eyes)
Takes pictures of your poker table:
- Uses `mss` library—super fast, works on Windows/Mac/Linux
- You configure which parts of screen to capture (cards, pot, bets) in `config.yaml`
- Runs in background thread so it doesn't slow down analysis
- Captures 2-5 times per second (adjustable)

### 5.3 Card Detection (The Card Reader)
Recognizes cards in screenshots:
- Uses YOLOv8 AI model trained on thousands of poker card images
- Works with GPU for speed (<500ms) or CPU if no GPU available
- Backup method: Template matching if AI isn't confident
- Handles different card designs, lighting, and angles
- Output: "Ace of Spades at position X, confidence 98%"

### 5.4 OCR Engine (The Number Reader)
Reads text from screen:
- Uses PaddleOCR to extract pot sizes, bets, and chip stacks
- Enhances image quality first (sharpen, adjust contrast) for better accuracy
- Validates results (e.g., pot can't be smaller than the bet)
- Processes in <200ms
- Targets: pot amount, bet sizes, player stacks, blind levels

### 5.5 Game State Manager (The Tracker)
Keeps track of what's happening:
- Knows current stage: preflop, flop, turn, or river
- Tracks who's still in the hand and who folded
- Records all actions: "Player 2 raised to $50, Player 3 folded..."
- Identifies your position (button, small blind, etc.)
- Detects when new hand starts or street changes

### 5.6 Opponent Profiler (The Scout)
Builds profiles on each player:
- **VPIP**: How often they play hands (loose vs tight)
- **PFR**: How often they raise preflop (aggressive vs passive)
- **3-Bet %**: How often they re-raise
- **Aggression**: Do they bet/raise or just call?
- Saves profiles locally so it remembers players across sessions
- Classifies player types: "tight-aggressive", "loose-passive", etc.

### 5.7 Range Estimator (The Detective)
Figures out what opponents might have:
- Starts with standard ranges based on position
- Narrows down after each action (if they raised, they probably don't have 72o)
- Adjusts based on board cards (if flop is all hearts, flush draws are likely)
- Assigns probability to each possible hand
- Calculates your equity against their entire range

### 5.8 Decision Engine (The Strategist)
Decides what you should do:
- Calculates pot odds: "You need to call $50 to win $200 = 25% equity needed"
- Compares to your actual equity: "You have 45% equity"
- Computes expected value (EV) for each option
- Makes recommendation: FOLD / CALL / RAISE
- Explains why: "Call: You have 45% equity vs 25% needed. +EV of $40"

### 5.9 UI Overlay (The Display)
Shows advice on your screen:
- Transparent window that stays on top
- Color-coded: 🟢 Green = strong play, 🟡 Yellow = marginal, 🔴 Red = fold
- Shows: Action, equity %, pot odds, reasoning, opponent stats
- Keyboard shortcuts: F1 (hide/show), F2 (refresh), F3 (settings), F4 (pause)
- Customizable: move it, resize it, adjust transparency

---

## 6. Data Flow

**Step-by-Step: From Screenshot to Advice**

1. **Screenshot Taken** (50ms): Capture module grabs image of poker table
2. **Cards Detected** (500ms): AI identifies your cards and community cards
3. **Numbers Read** (200ms): OCR extracts pot size, bets, and stacks
4. **Game State Updated** (50ms): System understands current situation
5. **Opponents Analyzed** (100ms): Profiler checks player stats and tendencies
6. **Ranges Estimated** (1000ms): Figures out what hands opponents likely have
7. **Equity Calculated** (500ms): Computes your win probability vs their ranges
8. **Decision Made** (100ms): Evaluates fold/call/raise options with EV calculations
9. **Advice Displayed** (50ms): Overlay shows recommendation with reasoning
10. **Loop Repeats**: Process runs continuously every 0.5 seconds

**Total Time**: ~2.5 seconds from capture to advice on screen (target: <3 seconds)

---

## 7. Performance Goals

**Speed Targets (How Fast Each Part Needs to Be):**

| What It Does | Target Speed | Why This Matters |
|--------------|--------------|------------------|
| **Total Response Time** | <3 seconds | You need advice before time runs out |
| **Card Detection** | <500ms | Slowest part—needs GPU acceleration |
| **OCR (Reading Numbers)** | <200ms | Fast enough with preprocessing |
| **Range Estimation** | <1 second | Complex calculations, biggest bottleneck |
| **Equity Calculation** | <500ms | Uses precomputed tables for speed |
| **Decision Logic** | <100ms | Simple math once equity is known |
| **Screen Capture** | <50ms | Runs in background, doesn't block |
| **Database Lookups** | <1ms | Cached in Redis for instant access |
| **UI Display** | <50ms | Just updating text on screen |

**How We'll Make It Fast:**
- Use GPU for AI card detection (10x faster than CPU)
- Cache poker data in Redis (no disk reads during play)
- Run screen capture in separate thread (doesn't slow down analysis)
- Precompute equity tables (no calculations during game)
- Update ranges incrementally (don't recalculate from scratch each time)

---

## 8. Development Phases

**12-Week Build Plan (What to Build When):**

### Phase 1: Foundation (Weeks 1-2)
**Build the knowledge base**
- Create hand rankings database (all 169 starting hands)
- Compile GTO strategy tables from poker solvers
- Build equity lookup tables for common situations
- Set up Redis for fast data access
- **Deliverable**: Databases ready, can query hand strength instantly

### Phase 2: Vision System (Weeks 3-5)
**Teach JARVIS to see**
- Implement screen capture with `mss` library
- Collect poker card images for training
- Train YOLOv8 model to recognize cards (target: 98% accuracy)
- Integrate PaddleOCR for reading numbers
- Test on pokernow.club at different resolutions
- **Deliverable**: Can capture screen and identify cards/numbers

### Phase 3: Game Understanding (Weeks 5-6)
**Teach JARVIS poker rules**
- Build game state manager (tracks stage, players, actions)
- Implement position detection (button, blinds, etc.)
- Add action tracking (who bet what, when)
- Handle edge cases (disconnects, new hands starting)
- **Deliverable**: System understands what's happening in the game

### Phase 4: Opponent Analysis (Weeks 6-7)
**Teach JARVIS to read players**
- Design opponent profile database schema
- Implement stat tracking (VPIP, PFR, aggression, etc.)
- Add player type classification (tight/loose, passive/aggressive)
- Create local storage for remembering players
- **Deliverable**: Builds profiles on opponents over time

### Phase 5: Strategic Brain (Weeks 7-9)
**Teach JARVIS strategy**
- Implement range estimation (what opponents likely have)
- Build range narrowing logic (update based on actions)
- Add board texture analysis (flush draws, straight draws, etc.)
- Create equity calculator (your win % vs opponent ranges)
- Test against known poker scenarios
- **Deliverable**: Can estimate opponent hands and calculate equity

### Phase 6: Decision Making (Weeks 9-10)
**Teach JARVIS to give advice**
- Build pot odds calculator
- Implement EV (expected value) calculations
- Create recommendation logic (fold/call/raise)
- Add reasoning text generation ("Call because...")
- Validate against GTO solver outputs
- **Deliverable**: Makes correct strategic recommendations

### Phase 7: User Interface (Weeks 10-11)
**Make JARVIS visible**
- Design overlay mockups
- Build transparent window (PyQt6 or Electron)
- Add keyboard shortcuts (F1-F4)
- Create settings panel
- Test usability with real players
- **Deliverable**: Clean, easy-to-read overlay

### Phase 8: Polish & Launch (Weeks 11-12)
**Connect everything and test**
- Integrate all modules into complete pipeline
- End-to-end testing with live poker games
- Performance optimization (hit <3 second target)
- Bug fixes and edge case handling
- Write user documentation
- **Deliverable**: Fully working Poker JARVIS v1.0

**Timeline**: 3 months total, 1-2 developers full-time

---

## 9. Future Additions

**Cool Features for Version 2.0+:**

### Voice Advice 🎤
Hear recommendations instead of reading them:
- Text-to-speech: "Call, you have 45% equity"
- Adjustable voice speed and volume
- Audio alerts for critical decisions

### Hand History Review 📊
Learn from your sessions:
- Save every hand with JARVIS's recommendations
- Post-game analysis: "You lost $50 by calling here, should have folded"
- Identify your leaks and improvement areas
- Export to PokerTracker or Hold'em Manager format

### Range Visualization 📈
See what opponents might have:
- Visual heat map of opponent's likely hands
- Interactive range explorer for learning
- Show on overlay: "Opponent has top pair+ 60% of the time"

### Learning Modes 🎓
Adjust advice to your skill level:
- **Beginner Mode**: Detailed explanations, conservative advice
- **Advanced Mode**: GTO-focused, assumes skilled opponents
- **Custom Mode**: Adjust aggression, risk tolerance, bluff frequency

### Multi-Table Support 🎰
Play multiple tables at once:
- Detect and track 2-4 tables simultaneously
- Separate overlay for each table
- Priority system: focuses on table where you need to act soon

### Mobile Companion App 📱
Monitor from your phone:
- Real-time session stats (win rate, hands played)
- Push notifications for interesting hands
- Cloud sync for opponent profiles across devices

### Tournament Mode 🏆
Specialized advice for tournaments:
- ICM (Independent Chip Model) calculations
- Bubble factor adjustments
- Push/fold charts for short stacks

---

## 10. Setup Checklist

### Software Prerequisites
- [ ] Python 3.11 or higher installed
- [ ] CUDA Toolkit 11.8+ (for GPU acceleration)
- [ ] Redis server installed and running
- [ ] Git for version control

### Python Dependencies
```bash
pip install fastapi uvicorn torch torchvision yolov8 paddleocr redis mss opencv-python numpy pandas pyyaml
```

### Environment Setup
1. Clone repository: `git clone <repo-url>`
2. Create virtual environment: `python -m venv venv`
3. Activate environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
4. Install dependencies: `pip install -r requirements.txt`
5. Download YOLOv8 weights: Place in `models/yolov8_cards.pt`
6. Configure screen regions: Edit `config/config.yaml` with your screen setup
7. Start Redis: `redis-server`
8. Initialize databases: `python scripts/init_databases.py`

### Testing Setup
- [ ] Open pokernow.club in browser
- [ ] Run screen capture test: `python tests/test_capture.py`
- [ ] Verify card detection: `python tests/test_detection.py`
- [ ] Check OCR accuracy: `python tests/test_ocr.py`
- [ ] Launch overlay: `python src/ui/overlay.py`

### Configuration
- Edit `config/config.yaml` to set:
  - Screen regions for cards, pot, bets
  - Performance settings (GPU, frame rate)
  - UI preferences (opacity, position)
  - Strategy settings (aggression level, risk tolerance)

---

## Project Timeline

**Total Duration**: 12 weeks (3 months)

**Milestones**:
- End of Month 1: Core vision pipeline complete (capture, detection, OCR)
- End of Month 2: Analysis layer complete (game state, profiling, ranges)
- End of Month 3: Full system integration with UI overlay

**Team Requirements**: 1-2 developers (full-time equivalent)

---

## Success Metrics

- **Accuracy**: >95% card detection accuracy, >90% OCR accuracy
- **Performance**: <3 second total response time in 95% of cases
- **Reliability**: <1% crash rate during 100-hand sessions
- **User Satisfaction**: Positive feedback on recommendation quality and UI usability

---

*Document Version: 1.0*  
*Last Updated: January 2025*  
*Project Lead: [Your Name]*
