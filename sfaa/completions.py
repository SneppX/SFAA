"""Native shell completion scripts for the SFAA CLI."""

from __future__ import annotations


_BASH = r"""_sfaa_complete() {
    local cur command
    COMPREPLY=()
    cur="${COMP_WORDS[COMP_CWORD]}"
    command="${COMP_WORDS[1]}"

    if (( COMP_CWORD == 1 )); then
        COMPREPLY=( $(compgen -W "list search show categories stats update doctor completion related dependencies export version mcp" -- "$cur") )
        return 0
    fi

    case "$command" in
        list)
            if (( COMP_CWORD == 2 )); then
                COMPREPLY=( $(compgen -W "skills agents" -- "$cur") )
            else
                COMPREPLY=( $(compgen -W "--category --limit --json" -- "$cur") )
            fi
            ;;
        search)
            if (( COMP_CWORD == 2 )); then
                COMPREPLY=( $(compgen -W "skills agents" -- "$cur") )
            else
                COMPREPLY=( $(compgen -W "--limit --category --json" -- "$cur") )
            fi
            ;;
        show)
            if (( COMP_CWORD == 2 )); then
                COMPREPLY=( $(compgen -W "skill agent" -- "$cur") )
            fi
            ;;
        related)
            if (( COMP_CWORD == 2 )); then
                COMPREPLY=( $(compgen -W "skill agent" -- "$cur") )
            else
                COMPREPLY=( $(compgen -W "--limit --json" -- "$cur") )
            fi
            ;;
        dependencies)
            COMPREPLY=( $(compgen -W "--json" -- "$cur") )
            ;;
        update)
            COMPREPLY=( $(compgen -W "--check --no-install --channel --version" -- "$cur") )
            ;;
        doctor)
            COMPREPLY=( $(compgen -W "--json" -- "$cur") )
            ;;
        completion)
            COMPREPLY=( $(compgen -W "bash zsh powershell" -- "$cur") )
            ;;
        export)
            if (( COMP_CWORD == 2 )); then
                COMPREPLY=( $(compgen -W "skill agent context copilot-agent copilot-skill" -- "$cur") )
            else
                COMPREPLY=( $(compgen -W "--output --include-skills --include-optional --target --force" -- "$cur") )
            fi
            ;;
        mcp)
            if (( COMP_CWORD == 2 )); then
                COMPREPLY=( $(compgen -W "serve" -- "$cur") )
            else
                COMPREPLY=( $(compgen -W "--transport --host --port" -- "$cur") )
            fi
            ;;
    esac
}
complete -F _sfaa_complete sfaa
"""


_ZSH = r"""#compdef sfaa

_sfaa() {
    local state
    _arguments -C \
        '1:command:->command' \
        '*::argument:->arguments'

    case "$state" in
        command)
            _values 'command' \
                'list[List skills or agents]' 'search[Search skills or agents]' \
                'show[Display an entry]' 'categories[List categories]' 'stats[Show catalog counts]' \
                'update[Check or install updates]' 'doctor[Diagnose installation]' \
                'completion[Print shell completion]' 'related[Find related entries]' \
                'dependencies[Inspect agent dependencies]' 'export[Export Markdown]' \
                'version[Show version]' 'mcp[Run the MCP server]'
            ;;
        arguments)
            case $words[2] in
                list)
                    if (( CURRENT == 3 )); then
                        _values 'kind' 'skills' 'agents'
                    else
                        _arguments '--category[Filter by category]:category:' '--limit[Maximum results]:limit:' '--json[Emit JSON]'
                    fi
                    ;;
                search)
                    if (( CURRENT == 3 )); then
                        _values 'kind' 'skills' 'agents'
                    else
                        _arguments '--limit[Maximum results]:limit:' '--category[Filter by category]:category:' '--json[Emit JSON]'
                    fi
                    ;;
                show)
                    if (( CURRENT == 3 )); then
                        _values 'kind' 'skill' 'agent'
                    fi
                    ;;
                related)
                    if (( CURRENT == 3 )); then
                        _values 'kind' 'skill' 'agent'
                    else
                        _arguments '--limit[Maximum results]:limit:' '--json[Emit JSON]'
                    fi
                    ;;
                update)
                    _arguments '--check[Check without installing]' '--no-install[Check without installing]' '--channel[Release channel]:channel:(stable beta)' '--version[Published version]:version:'
                    ;;
                doctor)
                    _arguments '--json[Emit machine-readable JSON]'
                    ;;
                completion)
                    _values 'shell' 'bash' 'zsh' 'powershell'
                    ;;
                export)
                    if (( CURRENT == 3 )); then
                        _values 'export kind' 'skill' 'agent' 'context' 'copilot-agent' 'copilot-skill'
                    else
                        _arguments '--output[Destination]:directory:_files -/' '--force[Overwrite existing files]' '--include-skills[Include declared skills]' '--include-optional[Include optional skills]' '--target[Copilot target]:target:(github-copilot vscode)'
                    fi
                    ;;
                mcp)
                    if (( CURRENT == 3 )); then
                        _values 'MCP command' 'serve'
                    else
                        _arguments '--transport[Transport]:transport:(stdio streamable-http)' '--host[HTTP bind host]:host:' '--port[HTTP port]:port:'
                    fi
                    ;;
            esac
            ;;
    esac
}

_sfaa "$@"
"""


_POWERSHELL = r"""Register-ArgumentCompleter -Native -CommandName sfaa -ScriptBlock {
    param($wordToComplete, $commandAst, $cursorPosition)

    $tokens = @($commandAst.CommandElements | ForEach-Object { $_.Extent.Text })
    $command = if ($tokens.Count -gt 1) { $tokens[1] } else { "" }
    $previous = if ($tokens.Count -gt 2) { $tokens[-1] } else { "" }

    $candidates = switch ($command) {
        "" { @("list", "search", "show", "categories", "stats", "update", "doctor", "completion", "related", "dependencies", "export", "version", "mcp") }
        "list" { if ($previous -eq "list") { @("skills", "agents") } else { @("--category", "--limit", "--json") } }
        "search" { if ($previous -eq "search") { @("skills", "agents") } else { @("--limit", "--category", "--json") } }
        "show" { if ($previous -eq "show") { @("skill", "agent") } }
        "related" { if ($previous -eq "related") { @("skill", "agent") } else { @("--limit", "--json") } }
        "dependencies" { @("--json") }
        "update" { @("--check", "--no-install", "--channel", "stable", "beta", "--version") }
        "doctor" { @("--json") }
        "completion" { @("bash", "zsh", "powershell") }
        "export" { if ($previous -eq "export") { @("skill", "agent", "context", "copilot-agent", "copilot-skill") } else { @("--output", "--force", "--include-skills", "--include-optional", "--target") } }
        "mcp" { if ($previous -eq "mcp") { @("serve") } else { @("--transport", "stdio", "streamable-http", "--host", "--port") } }
        default { @() }
    }

    $candidates |
        Where-Object { $_ -like "$wordToComplete*" } |
        ForEach-Object {
            [System.Management.Automation.CompletionResult]::new(
                $_, $_, 'ParameterValue', $_
            )
        }
}
"""


def completion_script(shell: str) -> str:
    """Return a native completion script for a supported shell."""
    scripts = {
        "bash": _BASH,
        "zsh": _ZSH,
        "powershell": _POWERSHELL,
    }
    if not isinstance(shell, str) or shell not in scripts:
        raise ValueError("shell must be one of: bash, zsh, powershell.")
    return scripts[shell]
