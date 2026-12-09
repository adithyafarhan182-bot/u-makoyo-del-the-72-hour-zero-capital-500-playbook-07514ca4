#!/usr/bin/env python3
"""Writes the 72-hour zero-capital $500 playbook to /output/entry.txt."""

import os

PLAYBOOK = """$0->$500 in 72h: booking pages for dental clinics.
H0-2 BUILD w/ AI coding assistant: 1-page demo (services, slot picker, WhatsApp confirm), free on Vercel; $125 Stripe link ready.
H2-6 LIST: Google Maps "dental clinic [city]" -> 40 clinics, 4.5+ stars, no online booking; note owner/IG/WhatsApp.
H6-12 DM all 40 (IG/WhatsApp): "Hi Dr [Name], [Clinic]'s after-hours callers can't book, choose rivals. Your page's built: [link]. $250 ($200 page + $50 Google-review templates), $125 now / $125 live in 48h or refund. In your name?" ~6 replies, 2 yeses.
H12-24 BUMP once: "Dr [Name], demo expires [time tomorrow]; then I offer it onward." <2 yeses: same script/$250 to 40 salons/barbershops.
H24-60 DELIVER: collect $125 (Stripe/Wise/PayPal); AI clones demo (logo/colors/hours/services); link Google Business "Book" + 10 review templates.
H60-72 LIVE: 15-min Meet training; final $125 on completion. 2 x $250 = $500. "Know a phone-only clinic? Intro = free month of edits."
"""


def main() -> None:
    text = PLAYBOOK.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
