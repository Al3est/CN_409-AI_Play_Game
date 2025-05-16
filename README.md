# AI-Controlled Pacman

This is a modified version of the Pacman game that implements pause functionality, state management, and AI action execution interface. This implementation is separate from the original PythonPacman codebase to maintain compatibility while adding new features.

## Project Structure

```
AIPacman/
├── game.py          # Main game module with pause and state management
├── requirements.txt # Project dependencies
└── README.md       # Project documentation
```

## Features Implemented (Phase 1)

- Pause/Resume functionality
- Game state management system
- Game state capture mechanism
- AI action execution interface
- Basic game rendering

## Setup Instructions

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the game:
```bash
python game.py
```

## Controls

- Space: Pause/Resume game
- Close window to exit

## Game State Structure

The game maintains state information including:
- Player position
- Ghost positions
- Remaining dots
- Power pellets
- Score
- Power-up status

## AI Action Interface

The game provides an interface for AI control through the `execute_action` method, which accepts the following commands:
- UP
- DOWN
- LEFT
- RIGHT

## Development Status

Phase 1 implementation complete with basic functionality. Ready for testing and integration with AI module in Phase 2.