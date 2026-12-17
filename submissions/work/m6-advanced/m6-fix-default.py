from dataclasses import dataclass, field


@dataclass
class Cart:
    items: list = field(default_factory=list)


c1 = Cart()
c2 = Cart()
c1.items.append("pen")
print(c1.items)
print(c2.items)
from dataclasses import dataclass, field


@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)