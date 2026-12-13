set -euo pipefail

report=static-analysis-report.md
log=$(mktemp)
trap 'rm -f "$log"' EXIT
overall_status=0

{
    printf '# Статический анализ и тесты\n\n'
    printf -- '- %s\n' "$(python --version)"
    if [[ -n ${GITHUB_SHA:-} ]]; then
        printf -- '- Коммит `%s`\n' "$GITHUB_SHA"
    fi
} >"$report"

run_check() {
    local title=$1
    shift
    local status=0

    if "$@" >"$log" 2>&1; then
        status=0
    else
        status=$?
        if ((overall_status == 0)); then
            overall_status=$status
        fi
    fi

    printf '\n%s (exit %d)\n' "$title" "$status"
    cat "$log"
    {
        printf '\n## %s\n\n`' "$title"
        printf '%s' "$1"
        shift
        printf ' %s' "$@"
        printf '`\n\nКод возврата `%d`\n\n~~~~text\n' "$status"
        if [[ -s $log ]]; then
            cat "$log"
        else
            printf '(без вывода)\n'
        fi
        printf '\n~~~~\n'
    } >>"$report"
}

run_check '1. Black' python -m black --check --diff src tests vulture_whitelist.py
run_check '2. Flake8' python -m flake8 src --extend-ignore=CCR001
run_check '3. Когнитивная сложность' python -m flake8 src --select=CCR001 --max-cognitive-complexity=7
run_check '4. Pyrefly' pyrefly check --config pyrefly.toml
run_check '5. Vulture' python -m vulture src vulture_whitelist.py
run_check '6. Bandit' python -m bandit -r src --baseline bandit-baseline.json
run_check '7. Pytest' python -m pytest -q

printf '\nИтоговый код `%d`\n' "$overall_status" >>"$report"
exit "$overall_status"
