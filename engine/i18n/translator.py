import json
class LocalizationEngine:
    def __init__(self, locale="es_CL"): self.locale = locale
    def t(self, key): return key
