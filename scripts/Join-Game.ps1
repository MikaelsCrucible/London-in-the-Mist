[CmdletBinding()]
param([string]$Directory = (Get-Location).Path)
$ErrorActionPreference = 'Stop'
$Directory = (Resolve-Path -LiteralPath $Directory).Path
$name = 'London-in-the-Mist-1.0-Win64.zip'
$expected = @(
    'a435a4722be9601f6cd03fd8b8e21693932b51268846cf893f745978b15678df'
    '615664d802ba7122f57d8636fc81f72d9235580c557d4d6e0c011bc2ab90f0ad'
)
$whole = '7ea92487b844e35b4e7f1ebe2545ee70e3204a04e0d38ba9462a24745c00ef12'
$archive = Join-Path $Directory $name
$partial = "$archive.partial"
if (Test-Path -LiteralPath $archive) {
    if ((Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -eq $whole) {
        Write-Output "Already verified: $archive"
        return
    }
    throw "A different archive already exists. It will not be overwritten: $archive"
}
if (Test-Path -LiteralPath $partial) { throw "An unfinished file already exists: $partial" }
$parts = @("$archive.001","$archive.002")
for ($idx=0; $idx -lt $parts.Count; $idx++) {
    $part = $parts[$idx]
    if (!(Test-Path -LiteralPath $part -PathType Leaf)) { throw "Missing part: $part" }
    if ((Get-FileHash -LiteralPath $part -Algorithm SHA256).Hash -ne $expected[$idx]) {
        throw "Checksum mismatch. Download this part again: $part"
    }
}
$out = [System.IO.File]::Open($partial,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write,[System.IO.FileShare]::None)
try {
    foreach ($part in $parts) {
        $stream = [System.IO.File]::OpenRead($part)
        try { $stream.CopyTo($out,4194304) } finally { $stream.Dispose() }
    }
} finally { $out.Dispose() }
if ((Get-FileHash -LiteralPath $partial -Algorithm SHA256).Hash -ne $whole) {
    throw "The complete archive did not pass verification. Keep both original parts."
}
[System.IO.File]::Move($partial,$archive)
Write-Output "Verified. Extract the entire ZIP before playing: $archive"
