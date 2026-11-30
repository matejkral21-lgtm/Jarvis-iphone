"""Open a reviewed email draft in the user's default mail application.

This deliberately composes a draft only: it never authenticates to a mailbox,
sends mail, or automates a click on the Send button.
"""
from __future__ import annotations

import re
import urllib.parse
import webbrowser


def draft_email(parameters: dict, player=None) -> str:
    """Open a mailto draft with the supplied recipient, subject and body."""
    params = parameters or {}
    recipient = str(params.get("recipient", "")).strip()
    subject = str(params.get("subject", "")).strip()
    body = str(params.get("body", "")).strip()

    if not recipient:
        return "Please provide the recipient's email address. No draft was opened."
    if not body:
        return "Please provide the email text. No draft was opened."
    if len(recipient) > 254 or not re.fullmatch(
        r"[^\s@<>;,]+@[^\s@<>;,]+\.[^\s@<>;,]+", recipient
    ):
        return "The recipient must be one valid email address. No draft was opened."
    if len(subject) > 250:
        return "The subject is too long (maximum 250 characters). No draft was opened."
    if len(body) > 10_000:
        return "The draft is too long to pass safely to the mail app (maximum 10,000 characters). No draft was opened."

    # urlencode safely escapes CR/LF, ampersands and non-ASCII Czech text.
    query = urllib.parse.urlencode({"subject": subject, "body": body})
    mailto = f"mailto:{urllib.parse.quote(recipient, safe='@.+-_')}?{query}"
    try:
        opened = webbrowser.open(mailto, new=1)
    except Exception as exc:
        return f"Could not open the default email app: {exc}. No email was sent."
    if not opened:
        return "Could not open a default email app. No email was sent."

    if player:
        try:
            player.write_log(f"[email] Draft opened for {recipient}; not sent.")
        except Exception:
            pass
    return (
        f"Email draft opened for {recipient} in the default mail app. "
        "It has NOT been sent; review it and press Send yourself."
    )


TOOL = {
    "name": "draft_email",
    "description": (
        "Prepare a Czech or other-language email draft in the user's default "
        "mail application. Proofread the subject and body, preserve the user's "
        "meaning, and use the exact recipient email address. This tool only "
        "opens a draft: it NEVER sends the email. The user must review and press "
        "Send in their email app. Do not call if the address, subject or intended "
        "wording is unclear; ask first."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "recipient": {
                "type": "STRING",
                "description": "One exact recipient email address, e.g. name@example.com.",
            },
            "subject": {
                "type": "STRING",
                "description": "Concise, proofread email subject in the requested language.",
            },
            "body": {
                "type": "STRING",
                "description": "Proofread email body. Preserve the user's intent and facts.",
            },
        },
        "required": ["recipient", "subject", "body"],
    },
    "handler": draft_email,
}
