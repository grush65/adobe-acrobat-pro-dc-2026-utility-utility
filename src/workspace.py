# -*- coding: utf-8 -*-
"""Adobe Acrobat Pro DC 2026 Setup Utility (v2.3.6) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Adobe Acrobat Pro DC 2026 Setup Utility"
    version: str = "v2.3.6"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
