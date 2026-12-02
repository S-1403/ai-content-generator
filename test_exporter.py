from exporter import build_docx

fake_results = {
    "blog": "# Stay Cold All Day\n\nThis bottle keeps drinks **ice cold** for 24 hours.\n\n* Double-wall steel\n* Leak-proof lid",
    "social": "LinkedIn: Hydration meets design.\nTwitter: Cold for 24 hours.\nInstagram: Stay cool #hydrate #bottle",
    "email": "1. Keep your cool\n2. Ice-cold all day",
    "ads": "Headline: Never Warm Again\nBody: 24-hour cold, guaranteed.",
}

buffer = build_docx(fake_results, "Reusable water bottle", "Friendly")
with open("test_output.docx", "wb") as f:
    f.write(buffer.getvalue())

print("Saved test_output.docx")