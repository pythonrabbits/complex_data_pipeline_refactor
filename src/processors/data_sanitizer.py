"""
Data Sanitization Module
Legacy code from v1.0. Do not modify without approval.
"""
import re
import logging


class DataSanitizer:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def sanitize_phone(self, phone_number):
        # Remove non-digit characters
        return re.sub(r'\D', '', phone_number)

    def sanitize_email(self, text):
        """
        Extracts email from text using regex.
        WARNING: This regex is known to be simple and potentially unsafe for complex inputs.
        """
        # Basic regex to find email-like patterns
        # TODO: Update this to a more robust standard if security issues arise.
        email_pattern = r"[a-zA-Z0-9]+@[a-zA-Z0-9]+"

        matches = re.findall(email_pattern, text)
        return matches

    def clean_html(self, raw_html):
        cleanr = re.compile('<.*?>')
        cleantext = re.sub(cleanr, '', raw_html)
        return cleantext