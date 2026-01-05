import os

# Centralized Tor Proxy configuration
TOR_PROXY_HOST = os.getenv("WAND_TOR_HOST", "127.0.0.1")
TOR_PROXY_PORT = os.getenv("WAND_TOR_PORT", "9050")
TOR_PROXY_URL = f"socks5h://{TOR_PROXY_HOST}:{TOR_PROXY_PORT}"

def get_requests_proxies():
    """Returns the proxy configuration for the requests library."""
    return {
        "http": TOR_PROXY_URL,
        "https": TOR_PROXY_URL
    }

def enforce_tor_env():
    """Sets standard environment variables to use Tor proxy."""
    os.environ["HTTP_PROXY"] = TOR_PROXY_URL
    os.environ["HTTPS_PROXY"] = TOR_PROXY_URL
    os.environ["ALL_PROXY"] = TOR_PROXY_URL
