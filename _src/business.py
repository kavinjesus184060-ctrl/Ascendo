"""Business details the e-commerce rules ask for. Only the owner fills these in.
Empty values are simply not shown. After editing run: python _src/build_pages.py
"""
LEGAL_NAME = ""   # owner's full legal name (for a sole proprietor), e.g. "A. Name"
ADDRESS = ""      # principal business address, shown publicly on the contact page
EMAIL = ""        # customer care and grievance email, shown publicly

# Date the owner approved the yearly dark-pattern self-audit, e.g. "1 January 2027".
# The certificate page and its footer link are built only when this AND LEGAL_NAME are filled in.
AUDIT_APPROVED_ON = ""

CERT_PATH = "/dark-pattern-certificate/"
CERT_READY = bool(LEGAL_NAME and AUDIT_APPROVED_ON)
