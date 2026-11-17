import re
import unicodedata


class TextPipe:
    def __init__(self, name="textpipe"):
        self.name = name
        self.steps = []

    def add(self, name, fn):
        self.steps.append((name, fn))
        return self

    def run(self, text):
        cur = text
        for _, fn in self.steps:
            cur = fn(cur)
        return cur

    @staticmethod
    def normalize_unicode(s):
        return unicodedata.normalize("NFKC", s)

    @staticmethod
    def collapse_ws(s):
        return re.sub(r"\s+", " ", s).strip()

    @staticmethod
    def lower(s):
        return s.lower()

    @staticmethod
    def strip_punct(s):
        s = s.replace("_", " ")
        return " ".join(re.findall(r"\w+(?:'\w+)*", s))

    @staticmethod
    def tokens(s):
        return s.split()


def make_basic_pipe():
    return (TextPipe("basic")
            .add("unicode", TextPipe.normalize_unicode)
            .add("lower", TextPipe.lower)
            .add("punct", TextPipe.strip_punct)
            .add("ws", TextPipe.collapse_ws)
            .add("tokens", TextPipe.tokens))
