from dataclasses import dataclass, field


@dataclass
class Document:
    """
    Represents a parsed document.
    """

    content: str
    metadata: dict = field(default_factory=dict)


@dataclass
class Chunk:
    """
    Represents a chunk of a document.
    """

    id: int
    content: str
    metadata: dict = field(default_factory=dict)