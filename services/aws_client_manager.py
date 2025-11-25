import boto3
import threading
from botocore.client import BaseClient
from typing import Dict
from configs.aws_db_config import AWS_REGION


class AwsClientManager:
    """Thread-safe Singleton manager to share boto3 clients across AWS services."""

    _instances: Dict[str, BaseClient] = {}
    _lock: threading.Lock = threading.Lock()

    @classmethod
    def get_client(cls, service_name: str, region_name: str = AWS_REGION) -> BaseClient:
        """Return a shared boto3 client per service."""
        with cls._lock:
            if service_name not in cls._instances:
                cls._instances[service_name] = boto3.client(
                    service_name, region_name=region_name
                )
            return cls._instances[service_name]
