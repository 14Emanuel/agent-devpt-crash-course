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
        import google.adk.cli.utils.logs as logs
    except ImportError:
        print("[!] google-adk is not installed in the active Python environment.")
        sys.exit(1)

    # --- Patch 1: Telemetry serialization ---
    telemetry_file = Path(telemetry.__file__)
    content = telemetry_file.read_text(encoding="utf-8")

    if not ("thought_signature" in content and "isinstance(part.thought_signature, bytes)" in content):
        content = content.replace("json.dumps(args)", "json.dumps(args, default=str)")
        content = content.replace(
            "json.dumps(_build_llm_request_for_trace(llm_request))",
            "json.dumps(_build_llm_request_for_trace(llm_request), default=str)",
        )
        content = content.replace("for content in data\n      ])", "for content in data\n      ], default=str)")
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
    else:
        print(f"[✓] ADK telemetry is already patched: {telemetry_file}")

    # --- Patch 2: Windows symlink permission in logs.py ---
    logs_file = Path(logs.__file__)
    logs_content = logs_file.read_text(encoding="utf-8")
    if "except OSError:" not in logs_content:
        old_symlink = "  if os.path.islink(latest_log_link):\n    os.unlink(latest_log_link)\n  os.symlink(log_filepath, latest_log_link)\n\n  print(f'To access latest log: tail -F {latest_log_link}')"
        new_symlink = (
            "  try:\n"
            "    if os.path.islink(latest_log_link) or os.path.exists(latest_log_link):\n"
            "      os.unlink(latest_log_link)\n"
            "    os.symlink(log_filepath, latest_log_link)\n"
            "    print(f'To access latest log: tail -F {latest_log_link}')\n"
            "  except OSError:\n"
            "    pass"
        )
        if old_symlink in logs_content:
            logs_content = logs_content.replace(old_symlink, new_symlink)
            logs_file.write_text(logs_content, encoding="utf-8")
            print(f"[✓] Successfully patched ADK logs (Windows symlink fix): {logs_file}")
    else:
        print(f"[✓] ADK logs already patched: {logs_file}")


if __name__ == "__main__":
    apply_patch()
