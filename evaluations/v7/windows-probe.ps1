# Run from a project containing .agents/skills/mojo-language.
param(
    [Parameter(Mandatory)][string]$Prompt,
    [string]$CodexPath = 'codex.exe'
)
$ErrorActionPreference = 'Stop'
if (!(Test-Path -LiteralPath '.agents/skills/mojo-language/SKILL.md' -PathType Leaf)) {
    throw 'Run from the project containing the local Mojo installation.'
}
$cli = (Get-Command $CodexPath -CommandType Application -ErrorAction Stop).Source
$registration = [Environment]::GetEnvironmentVariable('CODEX_WINDOWS_REGISTERED_CORE', 'Process')
try {
    # A standalone CLI has no desktop Core package identity.
    [Environment]::SetEnvironmentVariable('CODEX_WINDOWS_REGISTERED_CORE', $null, 'Process')
    & $cli exec --ephemeral --skip-git-repo-check -s read-only --json -- $Prompt
    if ($LASTEXITCODE -ne 0) { throw "Codex exited with $LASTEXITCODE" }
} finally {
    [Environment]::SetEnvironmentVariable('CODEX_WINDOWS_REGISTERED_CORE', $registration, 'Process')
}
