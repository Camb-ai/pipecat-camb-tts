#
# Copyright (c) 2025, Camb.ai
#
# SPDX-License-Identifier: BSD-2-Clause
#

"""Camb.ai MARS-8 TTS integration for Pipecat."""

from .tts import CambTTSService, language_to_camb_language

__all__ = ["CambTTSService", "language_to_camb_language"]
__version__ = "0.1.0"
