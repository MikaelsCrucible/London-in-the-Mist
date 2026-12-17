param([string[]]$Kinds=@('fine_grained_wood','rusty_painted_metal','dark_planks','metal_plate','metal_plate_02'))
$ErrorActionPreference='Stop'
$root=Join-Path (Split-Path $PSScriptRoot -Parent|Split-Path -Parent) 'reference/MaterialSamples'
foreach($id in $Kinds) {
    $data=Get-Content -Raw -LiteralPath (Join-Path $root ($id+'.json'))|ConvertFrom-Json
    foreach($map in @('Diffuse','nor_dx','Rough','AO')) {
        $src=$data.$map.'2k'.jpg
        $to=Join-Path $root ($id+'_'+$map+'.jpg')
        if(([uri]$src.url).Host -notin @('dl.polyhaven.org','dl.polyhaven.com')){throw 'Unexpected asset host'}
        if((Test-Path -LiteralPath $to) -and ((Get-FileHash -LiteralPath $to -Algorithm MD5).Hash -eq $src.md5)){continue}
        try{
            Invoke-WebRequest -Uri $src.url -OutFile $to -TimeoutSec 50 -MaximumRetryCount 1
            if((Get-FileHash -LiteralPath $to -Algorithm MD5).Hash -ne $src.md5){throw 'texture hash mismatch'}
            Write-Output ($id+' '+$map+' '+$src.size)
        }catch{Write-Output $_.Exception.Message}
    }
}