import uuid_extensions
import uuid

def generate_id() -> str:
    """
    Generate a canonical UUIDv7 identifier for the platform.
    Returns the string representation of the UUIDv7.
    """
    return str(uuid_extensions.uuid7())

def generate_uuid() -> uuid.UUID:
    """
    Generate a canonical UUIDv7 object.
    """
    return uuid_extensions.uuid7()
