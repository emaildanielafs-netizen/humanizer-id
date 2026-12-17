import os

from mcp.server.mcpserver import MCPServer
from humanizer_id.engine import load_data, audit_text, fix_text

kalke, glosarium, kampus = load_data()

mcp = MCPServer("Humanizer ID")


@mcp.tool()
def audit(
    text: str,
    preset: str = "umum"
) -> dict:
    """Memeriksa teks bahasa Indonesia berdasarkan kaidah dan pedoman Humanizer-ID."""

    if not text.strip():
        raise ValueError("Teks tidak boleh kosong.")

    findings = audit_text(
        text, kalke, glosarium, kampus, preset
    )

    return {"findings": findings}


@mcp.tool()
def humanize(
    text: str,
    preset: str = "umum"
) -> dict:
    """Memperbaiki teks bahasa Indonesia menggunakan mesin Humanizer-ID."""

    if not text.strip():
        raise ValueError("Teks tidak boleh kosong.")

    result, count, log = fix_text(
        text, kalke, glosarium, kampus, preset
    )

    return {
        "result": result,
        "total_fixes": count,
        "log": log
    }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))

    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
        stateless_http=True,
        json_response=True
    )
