# Studio installer for Windows. Installs or updates all ten commands for Claude Code, Codex and Antigravity.
#   irm https://raw.githubusercontent.com/mans-dev1/skils-desing_mancho/main/install.ps1 | iex
# No administrator rights. Does not change client settings and never replaces somebody else's skill.
# ASCII only: Windows PowerShell 5.1 reads scripts without a BOM in the system code page.
param(
    [string]$Source,                                  # local "studio" folder instead of the download
    [string]$Ref = 'main',
    [string]$Target = (Join-Path $env:LOCALAPPDATA 'Studio'),
    [switch]$Remove
)

& {
    $ErrorActionPreference = 'Stop'
    $ProgressPreference = 'SilentlyContinue'
    $repo = 'mans-dev1/skils-desing_mancho'
    $names = @('studio') + (2..10 | ForEach-Object { 'studio-{0:d2}' -f $_ })
    $utf8 = New-Object Text.UTF8Encoding $false
    function Say($text) { Write-Host "Studio: $text" }

    if ($env:OS -ne 'Windows_NT') { throw 'Studio: this installer supports Windows only.' }
    $claude = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }
    $clients = [ordered]@{
        'Claude Code' = Join-Path $claude 'skills'
        'Codex'       = Join-Path $HOME '.agents\skills'
        'Antigravity' = Join-Path $HOME '.gemini\config\skills'
    }

    # A link belongs to Studio only when it points into this installation.
    function Test-Own($path, $name) {
        $item = Get-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue
        if (-not $item) { return $null }
        $to = @($item.Target)[0]
        return [bool]($item.LinkType -and $to -and ($to.TrimEnd('\') -eq (Join-Path $Target "entry\$name")))
    }
    $marker = Join-Path $Target '.studio-install'

    if ($Remove) {
        foreach ($dir in $clients.Values) {
            foreach ($name in $names) {
                $path = Join-Path $dir $name
                # Deletes the link itself, not the folder behind it.
                if (Test-Own $path $name) { [IO.Directory]::Delete($path, $false) }
            }
        }
        Say "commands removed. Files, saved versions and preferences stay in $Target"
        return
    }

    # Look for conflicts before changing anything.
    $busy = foreach ($dir in $clients.Values) { foreach ($name in $names) { $p = Join-Path $dir $name; if ((Test-Own $p $name) -eq $false) { $p } } }
    if ($busy) { throw "Studio: these skills already exist and were not installed by this script. Move them away and run again. Nothing was changed.`n$($busy -join "`n")" }
    if ((Test-Path -LiteralPath $Target) -and -not (Test-Path -LiteralPath $marker)) { throw "Studio: $Target exists and was not created by this installer. Nothing was changed." }

    # Python 3.13 or newer
    function Find-Python {
        $list = @()
        $cmd = Get-Command python.exe -ErrorAction SilentlyContinue | Where-Object { $_.Source -notlike '*\WindowsApps\*' } | Select-Object -First 1
        if ($cmd) { $list += $cmd.Source }
        $list += Get-ChildItem "$env:LOCALAPPDATA\Programs\Python\Python3*\python.exe", "$env:ProgramFiles\Python3*\python.exe" -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | ForEach-Object FullName
        foreach ($exe in $list) {
            $ok = & $exe -c 'import sys;print(int(sys.version_info[:2]>=(3,13)))'
            if ($ok -eq '1') { return $exe }
        }
    }
    $python = Find-Python
    if (-not $python) {
        if (-not (Get-Command winget.exe -ErrorAction SilentlyContinue)) { throw 'Studio: install Python 3.13 or newer from https://www.python.org/downloads/ and run again.' }
        Say 'installing Python 3.13 for the current user with winget'
        & winget.exe install --id Python.Python.3.13 --exact --source winget --scope user --silent --accept-package-agreements --accept-source-agreements | Out-Host
        $python = Find-Python
        if (-not $python) { throw 'Studio: Python was not installed. Get it from https://www.python.org/downloads/ and run again.' }
    }
    Say "Python $python"

    $work = "$Target.new"
    $old = "$Target.old"
    $temp = Join-Path ([IO.Path]::GetTempPath()) ('studio-' + [guid]::NewGuid().ToString('n'))
    try {
        if (-not $Source) {
            Say "downloading $repo ($Ref), about 40 MB"
            [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
            New-Item -ItemType Directory $temp | Out-Null
            Invoke-WebRequest -UseBasicParsing "https://codeload.github.com/$repo/zip/$Ref" -OutFile "$temp\studio.zip"
            Expand-Archive -LiteralPath "$temp\studio.zip" -DestinationPath "$temp\files"
            $Source = (Get-ChildItem "$temp\files" -Directory | Select-Object -First 1).FullName + '\studio'
        }
        if (-not (Test-Path -LiteralPath "$Source\entry\studio\SKILL.md")) { throw "Studio: no skill files in $Source" }

        # Prepare and test the new version beside the old one.
        if (Test-Path -LiteralPath $work) { Remove-Item -LiteralPath $work -Recurse -Force }
        Copy-Item -LiteralPath $Source -Destination $work -Recurse
        $onPath = (Get-Command python.exe -ErrorAction SilentlyContinue | Select-Object -First 1).Source
        $exe = $python.Replace('\', '/')
        $run = if ($onPath -eq $python) { 'python -B' } elseif ($exe -match ' ') { "& `"$exe`" -B" } else { "$exe -B" }
        $home_ = $Target.Replace('\', '/')
        foreach ($file in Get-ChildItem -LiteralPath $work -Recurse -File -Filter *.md) {
            $text = [IO.File]::ReadAllText($file.FullName, $utf8)
            $new = $text.Replace('{{STUDIO}}', $home_).Replace('python -B', $run)
            if ($new -cne $text) { [IO.File]::WriteAllText($file.FullName, $new, $utf8) }
        }
        [IO.File]::WriteAllText("$work\.studio-install", "$repo $Ref", $utf8)
        & $python -B "$work\library\catalog.py" verify | Out-Null
        if ($LASTEXITCODE) { throw 'Studio: the downloaded files did not pass verification. Nothing was changed.' }

        # Switch versions. Saved project versions and preferences move along.
        if (Test-Path -LiteralPath $Target) {
            if (Test-Path -LiteralPath $old) { throw "Studio: $old is left from an interrupted update. Check it and move it away." }
            Move-Item -LiteralPath $Target -Destination $old
        }
        try {
            foreach ($keep in 'memory', 'versions\vault', 'lab\node_modules') {
                if (Test-Path -LiteralPath "$old\$keep") { Move-Item -LiteralPath "$old\$keep" -Destination "$work\$keep" }
            }
            Move-Item -LiteralPath $work -Destination $Target
        } catch {
            foreach ($keep in 'memory', 'versions\vault', 'lab\node_modules') {
                if ((Test-Path -LiteralPath "$work\$keep") -and -not (Test-Path -LiteralPath "$old\$keep")) { Move-Item -LiteralPath "$work\$keep" -Destination "$old\$keep" }
            }
            if (Test-Path -LiteralPath $old) { Move-Item -LiteralPath $old -Destination $Target }
            throw
        }
        if (Test-Path -LiteralPath $old) { Remove-Item -LiteralPath $old -Recurse -Force }

        foreach ($client in $clients.GetEnumerator()) {
            New-Item -ItemType Directory -Force $client.Value | Out-Null
            foreach ($name in $names) {
                $path = Join-Path $client.Value $name
                if (-not (Test-Own $path $name)) { New-Item -ItemType Junction -Path $path -Target (Join-Path $Target "entry\$name") | Out-Null }
                if (-not (Test-Path -LiteralPath "$path\SKILL.md")) { throw "Studio: cannot read $path" }
            }
            Say "$($client.Key): 10 commands in $($client.Value)"
        }
        Say "ready in $Target. Open a new chat. Claude Code and Antigravity: /studio   Codex: `$studio"
    } finally {
        foreach ($path in $temp, $work) { if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path -Recurse -Force } }
    }
}
