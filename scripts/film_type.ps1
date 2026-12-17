. "$PSScriptRoot\settings.ps1"
Add-Type -AssemblyName WindowsBase
Add-Type -AssemblyName PresentationCore
# Layout cache for in-situ modelling, no font embedding in the game.
$text='黃斑蘭料理燈糕茶菜單鮮奶牛肉水餃包蒸飯店排麵點炒紅燒陳年鹵香菜白粥豆腐燉湖蘇獅頭春捲壽司醬麵食酒館韓式燒烤英倫味烏龍雞蛋仔糖水炸雞檸檬西餅茶館店港式鬆餅外帶外賣炸物布丁原味咖喱芝士香腸蜂蜜中華米西南河冰手製涼飲粉果上海小籠豬湯港澳甜品家常料理配花茶滷鴨臘味小籠湯包蝦中餐蔥油餅龍井手打熱紅豆餡餅點烤薯櫥窗販售湯솥핫도그떡볶이김밥치즈치킨한식'
$chars=[int[]]($text.ToCharArray()|ForEach-Object {[int]$_}|Sort-Object -Unique)
$Glyphs=@{}
foreach($Family in @('simhei.ttf','malgunbd.ttf')){
    $path=Join-Path "$env:SystemRoot\Fonts" $Family
    if(!(Test-Path -LiteralPath $path)){throw "Missing typeface $Family"}
    $g=[System.Windows.Media.GlyphTypeface]::new([Uri]::new($path))
    $Bank=@{}
    foreach($letter in $chars){
        if($letter -gt 10000 -and $Family -notin @('simhei.ttf','malgunbd.ttf')){continue}
        $index=$g.CharacterToGlyphMap[$letter]
        if(!$index){continue}
        $advance=$g.AdvanceWidths[$index]
        $curve=$g.GetGlyphOutline($index,1000.,1000.).GetFlattenedPathGeometry(1.311,[System.Windows.Media.ToleranceType]::Absolute)
        $contours=[System.Collections.Generic.List[object]]::new()
        foreach($fig in $curve.Figures){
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
        $Bank[[string]$letter]=@{advance=$advance*1000;outlines=$Contours.ToArray()}
    }
    $Glyphs[$Family]=$Bank
    Write-Output "$Family $($Bank.Count)"
}
ConvertTo-Json -InputObject $Glyphs -Compress -Depth 12 |Set-Content -LiteralPath 'build\first\type_extra.json' -Encoding utf8NoBOM
