import asyncio
import platform
from src.application.contracts import ILogger
from src.infrastructure.logger import logger


def setup_event_loop_policy(logger_instance: ILogger = logger):
    """Setup the best available event loop policy"""
    if platform.system() == 'Windows':
        logger_instance.info('Windows: using default asyncio')
        return 'default'

    try:
        import uvloop
        asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
        logger_instance.info('Using uvloop for maximum performance')
        return 'uvloop'
    except ImportError:
        logger_instance.info('uvloop not available, using default asyncio')
        return 'default'
    except Exception as e:
        logger_instance.warning(f'uvloop failed: {e}, using default asyncio')
        return 'default'