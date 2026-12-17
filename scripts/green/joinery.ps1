# Repack unmodified, vendor-provided texture channels for Unreal. DirectX tangent directions.
param([switch]$Tailor,[switch]$Ground)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -TypeDefinition @"
using System;
public static class PaintLayers {
    const int N=2048, W=4096;
    public static byte[] albedo=new byte[W*W*4], surface=new byte[W*W*4];
    public static string Channels(int tile,byte[] rgb,byte[] rough,byte[] normal,byte[] ao){
        int[] l=new int[256],r=new int[256],a=new int[256];
        for(int y=0,i=0;y<N;++y){
           int dst=((tile/2*N+y)*W+tile%2*N)*4;
           for(int x=0;x<N;++x,i+=4,dst+=4){
               albedo[dst]=rgb[i];albedo[dst+1]=rgb[i+1];albedo[dst+2]=rgb[i+2];albedo[dst+3]=rough[i+1];
               surface[dst]=ao[i+1];surface[dst+1]=normal[i+1];surface[dst+2]=normal[i+2];
               int v=(rgb[i]*19+rgb[i+1]*183+rgb[i+2]*54)>>8;
               surface[dst+3]=(byte)v;
               l[v]++;r[rough[i+1]]++;a[ao[i+1]]++;
           }
        }
        return "mean,p05,p95 (intensity "+Stats(l)+") (rough "+Stats(r)+") (AO "+Stats(a)+")";
    }
    static string Stats(int[] p){
       int l=0,h=0,n=0;long m=0;
       for(int z=0;z<256;++z){n+=p[z];m+=(long)p[z]*z;if(n<N*N/20)l=z;if(n<19*N*N/20)h=z;}
       return (m/N/N)+","+l+","+h;
    }
}
"@
$dir=Split-Path $PSScriptRoot -Parent|Split-Path -Parent
$source=Join-Path $dir 'reference/MaterialSamples'
function Read-LondonChannels([string]$path) {
  $image=[Drawing.Bitmap]::new($path)
  try {
    if($image.Width -ne 2048 -or $image.Height -lt 2048 -or $image.Height -gt 2092){throw "unexpected dimensions of $path"}
    $region=[Drawing.Rectangle]::new(0,[math]::Floor(($image.Height-2048)/2),2048,2048)
    $bits=$image.LockBits($region,[Drawing.Imaging.ImageLockMode]::ReadOnly,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
    if($bits.Stride -ne 8192){throw "BGRA channel layout $path"}
    $bytes=[byte[]]::new(2048*8192)
    [Runtime.InteropServices.Marshal]::Copy($bits.Scan0,$bytes,0,$bytes.Length)
    $image.UnlockBits($bits)
    return ,$bytes
  }finally{$image.Dispose()}
}
$layer=0
$stock=@('weathered_brown_planks','coated_pine','rusty_iron_02','metal_plate_02')
if($Tailor){$stock=@('terlenka','cotton_jersey','poly_wool_herringbone','brown_leather')}
if($Ground){$stock=@('worn_asphalt','park_dirt','sparse_grass','bark_platanus')}
foreach($id in $stock) {
    $maps=@{}
    $links=Get-Content -Raw -LiteralPath (Join-Path $source ($id+'.json'))|ConvertFrom-Json
    foreach ($tag in @('Diffuse','Rough','nor_dx','AO')){
        $path=Join-Path $source ($id+'_'+$tag+'.jpg')
        if((Get-FileHash -Algorithm MD5 -LiteralPath $path).Hash -ne $links.$tag.'2k'.jpg.md5){throw "asset mismatch $path"}
        $maps[$tag]=Read-LondonChannels $path
    }
    Write-Output ($id+' '+[PaintLayers]::Channels($layer,$maps.Diffuse,$maps.Rough,$maps.nor_dx,$maps.AO))
    $layer++
}
$registry=Join-Path $dir 'build/textures.json'
$images=Get-Content -LiteralPath $registry -Raw| ConvertFrom-Json -AsHashtable
if($Tailor){$registry=Join-Path $dir 'build/green/TailorImages.json';$images=[ordered]@{}}
if($Ground){$registry=Join-Path $dir 'build/green/GroundImages.json';$images=[ordered]@{}}
foreach($entry in @('AR','N')){
    $name=if($Ground){'T_Sward_'+$entry}elseif($Tailor){'T_Draper_'+$entry}else{'T_Joinery_'+$entry}
    $target=Join-Path $dir ('build/textures/'+$name+'.bin')
    if($entry -eq 'AR'){[IO.File]::WriteAllBytes($target,[PaintLayers]::albedo);$mode='Colour'}
    else{[IO.File]::WriteAllBytes($target,[PaintLayers]::surface);$mode='Masks'}
    $images[$name]=[ordered]@{file=$target;width=4096;height=4096;mode=$mode;slices=1;sha=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLower()}
}
$images|ConvertTo-Json -Depth 12|Set-Content -LiteralPath $registry -Encoding utf8NoBOM
