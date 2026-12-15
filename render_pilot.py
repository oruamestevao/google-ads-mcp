"""Read-only remote pilot entry point. Never starts without OAuth."""
import os
from pathlib import Path
from urllib.parse import urlparse

def main():
    required = ("GOOGLE_ADS_MCP_OAUTH_CLIENT_ID",
                "GOOGLE_ADS_MCP_OAUTH_CLIENT_SECRET",
                "GOOGLE_ADS_MCP_JWT_SIGNING_KEY")
    if any(not os.environ.get(key, "").strip() for key in required):
        raise SystemExit("Configure the required OAuth and signing secrets before starting.")
    base_url = os.environ.get("RENDER_EXTERNAL_URL", "").rstrip("/")
    parsed = urlparse(base_url)
    if (parsed.scheme != "https" or not parsed.hostname
            or not parsed.hostname.endswith(".onrender.com")
            or parsed.path or parsed.query or parsed.fragment
            or parsed.username or parsed.password or parsed.port):
        raise SystemExit("Expected a Render-provided HTTPS service URL.")
    os.environ["GOOGLE_ADS_MCP_BASE_URL"] = base_url
    os.environ["GOOGLE_ADS_MCP_TOOLS_CONFIG"] = str(Path(__file__).with_name("tools-config-readonly.yaml"))
    from ads_mcp.server import run_server
    run_server()

if __name__ == "__main__":
    main()
