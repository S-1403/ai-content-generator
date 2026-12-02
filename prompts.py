from langchain_core.prompts import PromptTemplate

BLOG_TEMPLATE = PromptTemplate.from_template(
    """You are an expert SEO content writer.
Write a blog post about the product below.

Product description: {product}
Tone: {tone}
Length: about {word_count} words

Requirements:
- Start with a catchy title
- Use short headings and paragraphs
- Include relevant keywords naturally
- End with a clear call to action
"""
)

SOCIAL_TEMPLATE = PromptTemplate.from_template(
    """You are a social media marketer.
Write one caption each for LinkedIn, Twitter and Instagram for this product.

Product description: {product}
Tone: {tone}

Format exactly like this:
LinkedIn: <caption>
Twitter: <caption under 280 characters>
Instagram: <caption with 5 relevant hashtags>
"""
)

EMAIL_TEMPLATE = PromptTemplate.from_template(
    """You are an email marketing expert.
Write 5 email subject lines for this product.

Product description: {product}
Tone: {tone}

Return a numbered list only. Keep each under 60 characters.
"""
)

AD_TEMPLATE = PromptTemplate.from_template(
    """You are a direct-response copywriter.
Write 3 short ad copy variations for this product.

Product description: {product}
Tone: {tone}

Each variation needs a headline and 1-2 lines of body text.
"""
)

TEMPLATES = {
    "blog": BLOG_TEMPLATE,
    "social": SOCIAL_TEMPLATE,
    "email": EMAIL_TEMPLATE,
    "ads": AD_TEMPLATE,
}