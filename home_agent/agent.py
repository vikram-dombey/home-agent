import json
import logging
from typing import Dict, Any
from .nlp_parser import NLPParser
from .device_controller import DeviceController

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class HomeAgent:
    """Main agent for controlling smart home devices via natural language."""
    
    def __init__(self, config_path: str):
        """
        Initialize the Home Agent.
        
        Args:
            config_path: Path to the devices.json configuration file
        """
        self.config = self._load_config(config_path)
        self.nlp_parser = NLPParser()
        self.device_controller = DeviceController(self.config)
    
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load device configuration from JSON file."""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.warning(f"Config file {config_path} not found. Using empty config.")
            return {}
    
    def execute_command(self, command: str) -> Dict[str, Any]:
        """
        Execute a natural language command.
        
        Args:
            command: Natural language command (e.g., "turn on gym lights")
            
        Returns:
            Dictionary with execution results
        """
        logger.info(f"Processing command: {command}")
        
        # Parse the natural language command
        parsed = self.nlp_parser.parse(command)
        logger.info(f"Parsed command: {parsed}")
        
        if not parsed.get('device'):
            return {"success": False, "error": "Could not identify device"}
        
        # Execute the action on the device
        result = self.device_controller.execute(
            device_name=parsed['device'],
            action=parsed['action'],
            value=parsed.get('value')
        )
        
        return result
    
    def get_device_status(self, device_name: str) -> Dict[str, Any]:
        """Get the current status of a device."""
        return self.device_controller.get_status(device_name)
    
    def list_devices(self) -> list:
        """List all configured devices."""
        return list(self.config.keys())
