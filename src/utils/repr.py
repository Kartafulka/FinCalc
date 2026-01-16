def beautiful_repr(cls: type):
    def _repr(self):
        attrs = []
        for attr, value in self.__dict__.items():
            attrs.append(f"{attr}={value}")
        return f"<{self.__class__.__name__} {', '.join(attrs)}>"
    cls.__repr__ = _repr
    return cls