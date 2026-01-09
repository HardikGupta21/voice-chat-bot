from typing import Optional


class ASRService:

    def transcribe(self, text: Optional[str] = None) -> str:
        if not text:
            return ""
        return text.strip()
