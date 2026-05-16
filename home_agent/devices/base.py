from abc import ABC, abstractmethod
from typing import Dict, Any

class SmartDevice(ABC):
    """Base class for smart home devices."""
    
    def __init__(self, name: str, config: Dict[str, Any]):
        """
        Initialize a smart device.
        
        Args:
            name: Device name
            config: Device configuration dictionary
        """
        self.name = name
        self.config = config
        self.is_on = False
        self.brightness = 100
    
    @abstractmethod
    def turn_on(self) -> Dict[str, Any]:
        """Turn the device on."""
        pass
    
    @abstractmethod
    def turn_off(self) -> Dict[str, Any]:
        """Turn the device off."""
        pass
    
    def dim(self, brightness: int) -> Dict[str, Any]:
        """Dim the device to a brightness level."""
        return self.set_brightness(brightness)
    
    def brighten(self, brightness: int) -> Dict[str, Any]:
        """Brighten the device to a brightness level."""
        return self.set_brightness(brightness)
    
    @abstractmethod
    def set_brightness(self, brightness: int) -> Dict[str, Any]:
        """Set device brightness."""
        pass
    
    @abstractmethod
    def get_status(self) -> Dict[str, Any]:
        """Get device status."""
        pass
