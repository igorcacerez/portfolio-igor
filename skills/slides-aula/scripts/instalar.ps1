# Instala/atualiza a skill nesta conta: copia skills/slides-aula para ~/.claude/skills/slides-aula
$orig = Split-Path -Parent $PSScriptRoot
$dest = Join-Path $HOME ".claude\skills\slides-aula"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -Recurse -Force (Join-Path $orig "*") $dest
Write-Output "Skill instalada em $dest"
