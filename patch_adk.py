"""Patch script for google-adk (<=0.3.0).

Fixes a known serialization issue where Gemini models return binary
`thought_signature` (bytes) during multi-turn chats, causing `telemetry.py`
to throw:
  TypeError: Object of type bytes is not JSON serializable
"""

import sys
from pathlib import Path


def apply_patch():
    try:
        import google.adk.telemetry as telemetry
    except ImportError:
        print("[!] google-adk is not installed in the active Python environment.")
        sys.exit(1)

    telemetry_file = Path(telemetry.__file__)
    content = telemetry_file.read_text(encoding="utf-8")

    if "thought_signature" in content and "isinstance(part.thought_signature, bytes)" in content:
        print(f"[✓] ADK telemetry is already patched: {telemetry_file}")
        return

    # 1. Safe serialization in trace_tool_call
    content = content.replace("json.dumps(args)", "json.dumps(args, default=str)")

    # 2. Safe serialization in trace_call_llm
    content = content.replace(
        "json.dumps(_build_llm_request_for_trace(llm_request))",
        "json.dumps(_build_llm_request_for_trace(llm_request), default=str)",
    )

    # 3. Safe serialization in trace_send_data
    content = content.replace("for content in data\n      ])", "for content in data\n      ], default=str)")

    # 4. Filter thought_signature bytes from trace parts
    old_parts = "parts = [part for part in content.parts if not part.inline_data]"
    new_parts = (
        "parts = []\n"
        "    for part in content.parts:\n"
        "      if getattr(part, 'inline_data', None):\n"
        "        continue\n"
        "      if hasattr(part, 'thought_signature') and isinstance(part.thought_signature, bytes):\n"
        "        part = types.Part(text=part.text)\n"
        "      parts.append(part)"
    )
    if old_parts in content:
        content = content.replace(old_parts, new_parts)

    telemetry_file.write_text(content, encoding="utf-8")
    print(f"[✓] Successfully patched ADK telemetry: {telemetry_file}")


if __name__ == "__main__":
    apply_patch()
