from dataclasses import dataclass


@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, text):
        major, minor, patch = map(int, text.split("."))
        return cls(major, minor, patch)

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"


versions = [Version.parse(s) for s in ["2.0.0", "1.10.0", "1.9.2", "1.9.10"]]
versions.sort()
print([str(v) for v in versions])
print(max(versions))
print(Version(1, 10, 0) in set(versions))