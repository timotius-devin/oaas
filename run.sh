#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -f ".env.example" ]; then
    echo "⚠️  .env.example not found — cannot bootstrap .env."
    exit 1
fi
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "⚠️  .env created from .env.example — please edit it with your API keys, then re-run."
    exit 1
fi

source .venv/bin/activate 2>/dev/null || { echo "No .venv found. Run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"; exit 1; }

PID_DIR="$SCRIPT_DIR/.pids"
mkdir -p "$PID_DIR"

BE_PORTS=(8001 8002 8003)
BE_NAMES=("calendar" "weather" "memory")

stop_be() {
    echo "Stopping MCP servers..."
    for name in "${BE_NAMES[@]}"; do
        pid_file="$PID_DIR/${name}.pid"
        if [ -f "$pid_file" ]; then
            pid=$(cat "$pid_file")
            if kill -0 "$pid" 2>/dev/null; then
                kill "$pid" 2>/dev/null && echo "  Stopped $name (pid $pid)"
            fi
            rm -f "$pid_file"
        fi
    done
    rm -rf "$PID_DIR"
    echo "Backend stopped."
}

start_be() {
    stop_be || true
    mkdir -p "$PID_DIR"
    echo "Starting MCP servers..."
    for i in "${!BE_NAMES[@]}"; do
        name="${BE_NAMES[$i]}"
        port="${BE_PORTS[$i]}"
        python "mcp_servers/${name}_server.py" "127.0.0.1" "$port" > "$PID_DIR/${name}.log" 2>&1 &
        echo $! > "$PID_DIR/${name}.pid"
        echo "  $name → http://127.0.0.1:$port (pid $(cat "$PID_DIR/${name}.pid"))"
    done
    echo "Backend running. PIDs in $PID_DIR/"
}

case "${1:-all}" in
    be)
        start_be
        wait
        ;;
    fe)
        streamlit run app.py
        ;;
    stop)
        stop_be
        ;;
    all)
        trap stop_be EXIT
        start_be
        echo ""
        echo "Starting Streamlit..."
        streamlit run app.py
        ;;
    *)
        echo "Usage: ./run.sh {be|fe|all|stop}"
        echo "  be    Start 3 MCP servers (calendar:8001, weather:8002, memory:8003)"
        echo "  fe    Start Streamlit frontend"
        echo "  all   Start both (Ctrl+C stops everything)"
        echo "  stop  Kill all MCP servers"
        exit 1
        ;;
esac
