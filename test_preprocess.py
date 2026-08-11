from src.preprocess import clean_text

sample_text = "Congratulations!!! You are SELECTED. Pay Rs 1999 urgently."
cleaned = clean_text(sample_text)

print("Original:", sample_text)
print("Cleaned:", cleaned)
