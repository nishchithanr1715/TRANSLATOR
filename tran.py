from deep_translator import GoogleTranslator

# Input from user
text = input("Enter English text: ")

# Translate English to Kannada
translated = GoogleTranslator(source='en', target='kn').translate(text)

# Print result
print("\nKannada Translation:")
print(translated)