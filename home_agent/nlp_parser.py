import re
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class NLPParser:
    """Parse natural language commands for smart home control."""
    
    # Action keywords mapping
    ACTION_KEYWORDS = {
        'turn on': 'on',
        'turn off': 'off',
        'switch on': 'on',
        'switch off': 'off',
        'enable': 'on',
        'disable': 'off',
        'dim': 'dim',
        'brighten': 'brighten',
        'set brightness': 'set_brightness',
    }
    
    def __init__(self):
        pass
    
    def parse(self, command: str) -> Dict[str, Any]:
        """
        Parse a natural language command.
        
        Args:
            command: Natural language command string
            
        Returns:
            Dictionary with parsed components: device, action, value
        """
        command_lower = command.lower().strip()
        
        parsed = {
            'action': None,
            'device': None,
            'value': None,
            'raw_command': command
        }
        
        # Extract action
        action = self._extract_action(command_lower)
        if action:
            parsed['action'] = action
        
        # Extract device name
        device = self._extract_device(command_lower)
        if device:
            parsed['device'] = device
        
        # Extract numeric value (for brightness/dimming)
        value = self._extract_value(command_lower)
        if value is not None:
            parsed['value'] = value
        
        return parsed
    
    def _extract_action(self, command: str) -> str:
        """Extract the action from the command."""
        for keyword, action in self.ACTION_KEYWORDS.items():
            if keyword in command:
                return action
        return None
    
    def _extract_device(self, command: str) -> str:
        """
        Extract the device name from the command.
        Looks for common device patterns.
        """
        # Remove action keywords to isolate device reference
        cleaned = command
        for keyword in self.ACTION_KEYWORDS.keys():
            cleaned = cleaned.replace(keyword, '')
        
        # Extract multi-word device names (e.g., "gym lights", "bedroom fan")
        # Look for patterns like "the X", "my X", or just "X"
        match = re.search(r'(?:the|my|all)?\s*([a-z]+(?:\s+[a-z]+)*)', cleaned)
        if match:
            device = match.group(1).strip()
            # Filter out common words that aren't device names
            if device not in ['and', 'to', 'at', 'in', 'on', 'off']:
                return device
        
        return None
    
    def _extract_value(self, command: str) -> int:
        """
        Extract numeric values from the command (e.g., brightness levels).
        """
        # Look for patterns like "50%" or "to 50"
        match = re.search(r'(?:to\s+)?(\d+)\s*%?', command)
        if match:
            return int(match.group(1))
        return None
