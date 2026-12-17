# Local text layout for modelled fascias and house numbers. Only placed
# outlines are built into the resulting meshes. No fonts are packaged.
. "$PSScriptRoot\settings.ps1"
Add-Type -AssemblyName WindowsBase
Add-Type -AssemblyName PresentationCore
$Glyphs=@{}
foreach($Family in @('Georgia Bold','Arial Bold','Georgia','Bahnschrift')){
    $Typeface=[System.Windows.Media.Typeface]::new($Family)
    $GlyphTypeface=$null
    if(!$Typeface.TryGetGlyphTypeface([ref]$GlyphTypeface)){throw "Missing typeface $Family"}
    $Bank=@{}
    $letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789&-.':/+ "
    foreach($Letter in $letters.ToCharArray()){
        $index=$GlyphTypeface.CharacterToGlyphMap[[int]$Letter]
        $advance=$GlyphTypeface.AdvanceWidths[$index]
        $Path0=$GlyphTypeface.GetGlyphOutline($index,1000.,1000.).GetFlattenedPathGeometry(1.42,[System.Windows.Media.ToleranceType]::Absolute)
        $Contours=[System.Collections.Generic.List[object]]::new()
        foreach($fig in $Path0.Figures){
            $points=[System.Collections.Generic.List[object]]::new()
            $points.Add(@([math]::Round($fig.StartPoint.X,2),[math]::Round(-$fig.StartPoint.Y,2)))
            foreach($line in $fig.Segments){
                if($line -is [System.Windows.Media.PolyLineSegment]){$pts=$line.Points}
                elseif($line -is [System.Windows.Media.LineSegment]){$pts=@($line.Point)}
                else{throw 'Unsupported outline'}
                foreach($p in $pts){$points.Add(@([math]::Round($p.X,2),[math]::Round(-$p.Y,2)))}
            }
            $Contours.Add($points.ToArray())
        }
        $Bank[[string]$Letter]=@{advance=$advance*1000;outlines=$Contours.ToArray()}
    }
    $Glyphs[$Family]=$Bank
    Write-Output "$Family $($Bank.Count)"
}
ConvertTo-Json -InputObject $Glyphs -Compress -Depth 12 | Set-Content -LiteralPath 'build\fabric\glyphs.json' -Encoding utf8NoBOM
