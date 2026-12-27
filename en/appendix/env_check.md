## Appendix H: Environment Check Tool

The following preflight diagnostic script, `check_env.sh`, checks OpenClaw’s core runtime dependencies.

```bash
#!/bin/bash
echo "=== OpenClaw Environment Check ==="
failed=0
if command -v node >/dev/null 2>&1; then
  node_version="$(node -p 'process.versions.node')"
  node_major="${node_version%%.*}"
  node_rest="${node_version#*.}"
  node_minor="${node_rest%%.*}"
  node_patch="${node_rest#*.}"; node_patch="${node_patch%%[!0-9]*}"
  echo "Node.js: v${node_version}"
  # Officially supported versions: 24.16+ / 26.1+. Node 22, 23, 25, and 26.0 are unsupported.
  node_supported=0
  case "$node_major" in
    24) [ "$node_minor" -ge 16 ] && node_supported=1 ;;
    26) [ "$node_minor" -ge 1 ] && node_supported=1 ;;
    *)  [ "$node_major" -ge 27 ] && node_supported=1 ;;
  esac
  if [ "$node_supported" -eq 0 ]; then
    echo "Warning: This Node version is not officially supported (requires 24.16+ or 26.1+. Node 22, 23, and 25 are unsupported). Upgrade to Node 26 if possible."
    failed=1
  elif [ "$node_major" -lt 26 ]; then
    echo "Note: This version is supported. Node 26 is recommended for new installations (official CI and the Linux installation script use Node 24)."
  fi
  # Recommended security patch levels: 24.24.0+ / 26.15.1+ (earlier versions can still run, but security audit reports runtime.node_security_patch)
  node_level=$(( node_minor * 1000 + ${node_patch:-0} ))
  if [ "$node_supported" -eq 1 ] && { { [ "$node_major" -eq 24 ] && [ "$node_level" -lt 24000 ]; } || { [ "$node_major" -eq 26 ] && [ "$node_level" -lt 15001 ]; }; }; then
    echo "Note: Upgrade to a recommended security patch release of Node 24.24.0+ or 26.15.1+."
  fi
else
  echo "Warning: Node.js is not installed (Node 26 is recommended. Officially supported versions are 24.16+ / 26.1+)."
  failed=1
fi
npm --version || echo "Note: npm is not installed. It is required if you install without the automated script."
docker --version || echo "Note: Docker is not installed (required for containerized deployments)."

echo "Testing network connectivity (official installation script)..."
curl -fsSL -m 5 -o /dev/null -w "install script: %{http_code}\n" https://openclaw.ai/install.sh || failed=1

echo "Testing runtime connectivity (model provider API, using OpenAI as an example. Substitute your provider as needed)..."
if [ -n "${OPENAI_API_KEY:-}" ]; then
  # Pass the header through stdin to keep the key out of the process list
  printf 'Authorization: Bearer %s\n' "$OPENAI_API_KEY" |
    curl -sS -m 10 -o /dev/null -w "llm provider: %{http_code}\n" -H @- https://api.openai.com/v1/models || failed=1
else
  curl -sS -m 10 -o /dev/null -w "llm provider: %{http_code}\n" https://api.openai.com/v1/models || failed=1
fi
echo "Note: 200 means authentication succeeded. 401 means authentication failed. 403 means access was denied."
echo "If the OpenClaw-managed proxy is enabled, running curl from the shell does not verify the runtime proxy route. Check proxy.enabled / proxy.proxyUrl or OPENCLAW_PROXY_URL and run openclaw proxy validate."
if [ "$failed" -ne 0 ]; then
  echo "Environment check failed. Fix the Node or network problem above first." >&2
  exit 1
fi
echo "Environment check complete"
```

The provider check tests connectivity. A timeout or connection failure makes the script exit with code 1. HTTP 401 or 403 shows that the server responded, even though it denied access.

**Expected output in a working environment**:

```text
=== OpenClaw Environment Check ===
Node.js: v26.15.1
11.20.0
Docker version 27.3.1, build ce1223035a
Testing network connectivity (official installation script)...
install script: 200
Testing runtime connectivity (model provider API, using OpenAI as an example. Substitute your provider as needed)...
llm provider: 200
Note: 200 means authentication succeeded. 401 means authentication failed. 403 means access was denied.
If the OpenClaw-managed proxy is enabled, running curl from the shell does not verify the runtime proxy route. Check proxy.enabled / proxy.proxyUrl or OPENCLAW_PROXY_URL and run openclaw proxy validate.
Environment check complete
```

**Common problems and troubleshooting**:

| Output | Meaning | Troubleshooting |
|------|------|---------|
| `Warning: Node.js is not installed` | Node.js is missing or not on PATH. | Run `nvm install 26` (recommended) or `nvm install 24`. |
| `Warning: This Node version is not officially supported` | The Node version is too old, or you’re running an unsupported release of Node 22, 23, or 25. | Upgrade to Node 26 (26.1+) or at least 24.16+. |
| `Note: Upgrade to a recommended security patch release` | The Node version is supported but falls below the officially recommended security patch level. | Upgrade to Node 24.24.0+ or 26.15.1+. If the Gateway service uses a different Node installation, upgrade it separately and restart the service. |
| `install script: 000` | Unable to connect to openclaw.ai. | Check your network, proxy, and DNS settings. |
| `llm provider: 401` | The API key is invalid or unset. | Check the `$OPENAI_API_KEY` environment variable. |
| `llm provider: 403` | Access was denied, for example, because the request came from an unsupported region. | Consult [OpenAI Error Codes](https://developers.openai.com/api/docs/guides/error-codes) to verify request permissions and check which regions the service supports. |
