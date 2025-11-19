# AI Pac-Man

This project is a Python-based implementation of the classic arcade game, Pac-Man, with a modern twist: the player is controlled by an AI powered by Google's Generative AI.

## Project Overview

The game is built from the ground up using the Pygame library for handling graphics, game logic, and user input. The core of this project, however, is the integration of an AI that plays the game.

## The AI Player

The Pac-Man character is controlled by an AI agent. This AI uses a generative model from Google to analyze the game state and make decisions.

### How it Works

1.  **Game State Capture**: At regular intervals, the game captures a screenshot of the current state of the board.
2.  **AI Analysis**: This image is sent to the Google Generative AI model along with a detailed prompt containing the game rules, strategic guidelines, and the available moves.
3.  **Decision Making**: The AI analyzes the visual data and the provided context to decide the next best move for Pac-Man. It considers factors like ghost positions, dot locations, and power-up availability.
4.  **Action**: The AI's chosen move is then executed in the game, controlling the Pac-Man character.

The game displays the AI's reasoning and chosen moves in a separate panel on the screen, providing insight into its decision-making process.

## Features

-   Classic Pac-Man gameplay including ghosts, pellets, and power-ups.
-   AI-controlled Pac-Man player.
-   Real-time visualization of the AI's decisions.
-   A game board based on the original Pac-Man level design.
-   Scoring system and multiple lives.

## Technologies Used

-   **Python**: The core programming language for the project.
-   **Pygame**: A set of Python modules designed for writing video games.
-   **Google Generative AI**: The AI model that powers the Pac-Man agent.
-   **NumPy**: For numerical operations.

## How To Use

### Prerequisites

- Python 3.x
- Pygame
- NumPy
- Requests
- Google Cloud SDK

You will also need a Google Cloud project with the Vertex AI API enabled.

### Installation and Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd AIPacman
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your environment variables:**
    This project requires you to set up Google Cloud credentials. Create a `.env` file in the root of the project and add the following lines:
    ```
    GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
    GOOGLE_CLOUD_LOCATION="your-gcp-location"
    ```
    Replace `"your-gcp-project-id"` and `"your-gcp-location"` with your Google Cloud project ID and location (e.g., `us-central1`).

4.  **Authenticate with Google Cloud:**
    Make sure you have the Google Cloud SDK installed and are authenticated. You can authenticate by running:
    ```bash
    gcloud auth application-default login
    ```

5.  **Run the game:**
    ```bash
    python pacman.py
    ```
