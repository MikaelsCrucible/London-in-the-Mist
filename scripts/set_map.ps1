param([string]$MapName,[ValidateSet('pilot','city','basin','boroughs','streets','riverbank','boroughsA','boroughsB','mayfair','chinatown','avenue','parkland','theatre','southwark','arcade','terrace','oxford','tavern','regent','george','georgian','soho','borough','capital','fitzrovia','greatportland','waterloo','southbank','saville','bank','thameswalk','strand2','victoria','meridian','britannia','portland','voyage','marlowe','skylark','wren','haymarket','greenlane','minster','whitehall','horseguards','abbeywalk','countyhall','waterfront','lamplight','chiswick','charing','nightfall','rainstreet','belvedere','gardenwalk','boatwalk','canaletto','icon','bridge','chatham','surrey','anchor','greenwich','southbank2','hungerford','landing','festival','wharves','arcades','mall','villas','churchill','watchtower','victors','brasswork','duke','pennant','college','abbots','cooper','plume','office','regency','walkabout','residence','refectory','grid')][string]$Set='pilot',[switch]$Playable)
. "$PSScriptRoot\settings.ps1"
$package="/Game/Thames/Maps/$MapName"
if($MapName -notmatch '^[a-zA-Z0-9_]+$' -or !(Test-Path -LiteralPath "$Root\Thames\Content\Thames\Maps\$MapName.umap")) {throw "Map not found: $MapName"}
$survey=Join-Path $Root "build\$Set\Survey"
Get-ChildItem -LiteralPath $survey -File | ForEach-Object {Copy-Item -LiteralPath $_.FullName -Destination "$Root\Thames\Content\Survey" -Force}
$engine=Join-Path $Root 'Thames\Config\DefaultEngine.ini'
$game=Join-Path $Root 'Thames\Config\DefaultGame.ini'
$mode=if($Playable){'/Script/Thames.ThamesGameMode'}else{'/Script/Engine.GameModeBase'}
$common=(Get-Content -LiteralPath $engine -Raw) -replace '(?m)^GameDefaultMap=.*', "GameDefaultMap=$package" -replace '(?m)^EditorStartupMap=.*',"EditorStartupMap=$package" -replace '(?m)^GlobalDefaultGameMode=.*',"GlobalDefaultGameMode=$mode"
Set-Content -LiteralPath $engine -Value $common -Encoding utf8NoBOM -NoNewline
$opts=(Get-Content -LiteralPath $game -Raw) -replace '(?m)^\+MapsToCook=.+\r?\n?', ''
$opts=$opts.TrimEnd()+"`n+MapsToCook=(FilePath=`"$package`")`n"
Set-Content -LiteralPath $game -Value $opts -Encoding utf8NoBOM -NoNewline
Write-Output "Active map $package | $mode"
