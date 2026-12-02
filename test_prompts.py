from prompts import TEMPLATES

print(TEMPLATES["blog"].format(
    product="A reusable water bottle that keeps drinks cold for 24 hours",
    tone="Friendly",
    word_count=500,
))