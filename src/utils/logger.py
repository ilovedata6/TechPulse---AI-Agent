"""
Logging Configuration Module
Provides structured logging for TechPulse Agent
"""

import sys
from pathlib import Path
from loguru import logger
from datetime import datetime

def setup_logger():
    """Configure logger with file and console outputs"""
    
    # Remove default handler
    logger.remove()
    
    # Create logs directory
    log_dir = Path(__file__).parent.parent.parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    # Console handler with color
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
        level="INFO",
        colorize=True
    )
    
    # File handler with rotation
    log_file = log_dir / "techpulse.log"
    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
        level="DEBUG",
        rotation="10 MB",
        retention="30 days",
        compression="zip"
    )
    
    return logger

# Initialize logger
app_logger = setup_logger()
