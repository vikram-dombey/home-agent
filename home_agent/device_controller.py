import logging
from typing import Dict, Any, Optional
from importlib import import_module

logger = logging.getLogger(__name__)

class DeviceController:
    """Controller for managing smart device operations."""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the device controller.
        
        Args:
            config: Device configuration dictionary
        """
        self.config = config
        self.devices = {}
        self._initialize_devices()
    
    def _initialize_devices(self):
        """Initialize device drivers based on configuration."""
        for device_name, device_config in self.config.items():
            try:
                device_type = device_config.get('type', 'wemo')
                
                # Dynamically import and initialize device driver
                if device_type == 'wemo':
                    from .devices.wemo import WemoDevice
                    device = WemoDevice(device_name, device_config)
                else:
                    logger.warning(f"Unknown device type: {device_type}")
                    continue
                
                self.devices[device_name] = device
                logger.info(f"Initialized device: {device_name}")
            except Exception as e:
                logger.error(f"Failed to initialize device {device_name}: {e}")
    
    def execute(self, device_name: str, action: str, value: Optional[int] = None) -> Dict[str, Any]:
        """
        Execute an action on a device.
        
        Args:
            device_name: Name of the device
            action: Action to perform (on, off, dim, etc.)
            value: Optional value for actions like brightness
            
        Returns:
            Dictionary with execution result
        """
        # Try exact match first
        device = self.devices.get(device_name)
        
        # Try fuzzy matching if exact match fails
        if not device:
            device = self._find_device_fuzzy(device_name)
        
        if not device:
            return {
                "success": False,
                "error": f"Device '{device_name}' not found"
            }
        
        try:
            if action == 'on':
                result = device.turn_on()
            elif action == 'off':
                result = device.turn_off()
            elif action == 'dim':
                result = device.dim(value or 50)
            elif action == 'brighten':
                result = device.brighten(value or 75)
            elif action == 'set_brightness':
                result = device.set_brightness(value or 50)
            else:
                return {
                    "success": False,
                    "error": f"Unknown action: {action}"
                }
            
            logger.info(f"Successfully executed {action} on {device_name}")
            return {
                "success": True,
                "device": device_name,
                "action": action,
                "result": result
            }
        except Exception as e:
            logger.error(f"Error executing action on {device_name}: {e}")
            return {
                "success": False,
                "device": device_name,
                "error": str(e)
            }
    
    def _find_device_fuzzy(self, device_name: str):
        """
        Try to find device with fuzzy matching.
        """
        device_name_lower = device_name.lower()
        
        for name, device in self.devices.items():
            if device_name_lower in name.lower() or name.lower() in device_name_lower:
                return device
        
        return None
    
    def get_status(self, device_name: str) -> Dict[str, Any]:
        """Get the current status of a device."""
        device = self.devices.get(device_name)
        if not device:
            return {"success": False, "error": f"Device not found: {device_name}"}
        
        return device.get_status()
