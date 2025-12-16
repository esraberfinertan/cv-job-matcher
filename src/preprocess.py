import re

def normalize(text: str) -> str:
	text = text.lower()
	test = re.sub(r"\s+", " ", text)
	return text.strip()