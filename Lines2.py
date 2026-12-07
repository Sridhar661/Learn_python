from collections import Counter
import re


def word_frequencies(text: str) -> dict[str, int]:
  words = re.findall(r"\b[a-z0-9']+\b", text.lower())
  return dict(Counter(words).most_common())


sample = "Python is fast, readable, and fun. Writing clean Python makes debugging easier."
print(word_frequencies(sample))