from dataclasses import dataclass, field


@dataclass
class Document:
    """
    Represents a parsed document.

    Every file (PDF, Word, Excel, TXT...) is converted
    into this unified structure.
    """

    content: str
    metadata: dict = field(default_factory=dict)