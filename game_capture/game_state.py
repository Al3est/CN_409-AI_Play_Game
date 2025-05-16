import pygame
import os

class GameStateCapture:
    def __init__(self, game_screen, width, height):
        self.game_screen = game_screen
        self.width = width
        self.height = height
        self.capture_dir = os.path.dirname(os.path.abspath(__file__))
        
    def capture_state(self, player_pos, ghost_positions, score, powerup, lives):
        """Capture the current game state and save it as an image"""
        # Create a copy of the game screen
        state_surface = self.game_screen.subsurface((0, 0, self.width, self.height)).copy()
        # state_surface = self.game_screen.copy()
        
        # Save the screenshot
        file_path = os.path.join(self.capture_dir, 'current_state.png')
        pygame.image.save(state_surface, file_path)
        
        # Return the state information
        return {
            'player_position': player_pos,
            'ghost_positions': ghost_positions,
            'score': score,
            'powerup_active': powerup,
            'lives': lives,
            'state_surface': state_surface,
            'image_path': file_path
        }