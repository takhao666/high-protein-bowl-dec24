"""Write the entry text to /output/entry.txt."""
import os

TEXT = 'Warm microwave rice, spoon over chili-crisp Greek yogurt, top with canned tuna, edamame, cucumber, soy and sesame: creamy, spicy, crunchy, 38g protein in 5 minutes.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)
