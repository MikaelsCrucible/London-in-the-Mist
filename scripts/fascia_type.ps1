. "$PSScriptRoot\settings.ps1"
Add-Type -AssemblyName WindowsBase
Add-Type -AssemblyName PresentationCore
# Layout cache for in-situ modelling, no font embedding in the game.
$source=Get-Content -Raw -LiteralPath 'data\addresses\units.json' -Encoding utf8|ConvertFrom-Json -AsHashtable
$special="№º&°–·/.,£!,:'#↑-®áéàèùêôóÓç’©국수포차와분식한글중화東京赤坂中國城中国城伦敦唐人街倫敦華埠華人協會倫敦華埠商會造福僑胞風調雨順國泰民安恭喜發財龍鳳大排檔文興酒家四季燒鵝燒味明爐烤鴨叉燒雲吞麵飯香港港式餐廳街頭小吃老地方好旺角九七大酒樓唐人餅家新鮮麵包蛋撻菠蘿包糕點點心珍珠奶茶早茶上海生煎四川小麵與啤酒彼儿小面餛飩陽城小菜館旺記中華門餅店日本拉麵盛世中華日月同輝千載續文脈四海太平天人共享萬代振金聲英倫呈祥福蔭英倫騰達可安居政教興和隨聖道氣通華埠生財惟奮鬥神州富樂現清明韓國烤肉包子漢字文化藝術書店光華書店"
$special+='松鶴樓松鹤楼蘇州蘇式麵館好年華爵祿街爵禄街烏葉乌叶吳先生奶茶港式雞蛋仔點心包子倫敦英國唐人街手作咖啡茶飲'
$augmented=''
if(Test-Path -LiteralPath 'build\tenements\units.json'){
    $records=Get-Content -Raw -LiteralPath 'build\tenements\units.json' -Encoding utf8|ConvertFrom-Json -AsHashtable
    $augmented=-join ($records.entries.sign)
}
$text=$augmented+(-join ($source.entries.sign))+$special+(-join ((32..126)|ForEach-Object {[char]$_}))
$chars=[int[]]($text.ToCharArray()|ForEach-Object {[int]$_}|Sort-Object -Unique)
$Glyphs=@{}
foreach($Family in @('georgiab.ttf','arialbd.ttf','BASKVILL.TTF','bahnschrift.ttf','OLDENGL.TTF','BOD_R.TTF','timesi.ttf','ITCEDSCR.TTF','simhei.ttf','malgunbd.ttf')){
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
ConvertTo-Json -InputObject $Glyphs -Compress -Depth 12 |Set-Content -LiteralPath 'build\fabric\type_layout.json' -Encoding utf8NoBOM
