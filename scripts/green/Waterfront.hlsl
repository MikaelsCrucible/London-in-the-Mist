    // The B channel is a separate inward feather for this pass alone.
    // Projection is in survey metres, so shared wall panels do not repeat as a group.
    #if defined(TH_Solid)
    // A small extension for paintwork and dyed cloth. 512 original swatches
    // and all other shaders retain their physical response and reserved UVs.
    [branch] if(Key.y >= 2047.5 && Key.y <= 32760.)
    {
        float gwPower=clamp(floor(log2(Key.y+0.25)),11.,14.);
        float gwCode=(gwPower-11.)*1024. + round(Key.y*exp2(10.-gwPower))-1024.;
        float3 gwRGB = fmod(floor(gwCode*float3(0.00390625,0.0625,1.)),16.)/15.;
        col=pow(max(0.036,gwRGB),2.2);
        if (refId==48.) {Micro=.214; Shine=.282; SpecPower=.641;}
    }
    #endif
    float gwArea=faSite.b*(1.-smoothstep(.074,.36,faSpan));
    #if defined(TH_Fabric) || defined(TH_Solid)
    float gwWall=1.-smoothstep(.31,.81,abs(faN.z));
    float gwStone=0.,gwWood=0.,gwHardware=0.,gwHorizontal=0.,gwAsphalt=0.,gwMetal=0.;
    #if defined(TH_Fabric)
        gwStone=saturate(faBrick+faAshlar)*float(Key.y<875.);
        gwHorizontal=float(refId==249.||refId==102.||refId==320.||refId==157.)*(1.-gwWall);
        gwAsphalt=float(refId==303.)*(1.-gwWall);
    #else
        gwStone=float(refId==131||refId==70||refId==101||refId==1||refId==211||refId==200||refId==220||refId==299||refId==147);
        gwWood=float(refId==358||refId==233||refId==384||refId==55);
        gwMetal=float(refId==305||refId==334||refId==105||refId==133||refId==226||refId==34);
        gwHardware=saturate(gwMetal+faMetal+gwWood+float(refId==32||refId==14||refId==353||refId==324||refId==359));
    #endif
    float gwGround=saturate(gwHorizontal+gwAsphalt);
    float gwMask=gwArea*saturate(gwStone+gwHardware+gwGround);
    [branch] if(gwMask>.0005)
    {
        float3 gwDown=lerp(float3(-.079,.9969,.0),float3(0.,0.,1.),gwWall);
        float3 gwAcross=lerp(float3(.9969,.079,.0),float3(.088,.996,.0),gwWall*step(abs(faN.y),abs(faN.x)));
        float2 gwUv=float2(dot(gwAcross,p),dot(gwDown,p));
        float2 gwDx=float2(dot(gwAcross,faX),dot(gwDown,faX));
        float2 gwDy=float2(dot(gwAcross,faY),dot(gwDown,faY));
        float4 gwBloom=Grain.SampleGrad(GrainSampler,gwUv*.043,gwDx*.043,gwDy*.043);
        float4 gwSalt=Grain.SampleGrad(GrainSampler,gwUv*.277,gwDx*.277,gwDy*.277);
        float4 gwFine=Grain.SampleGrad(GrainSampler,gwUv*2.26,gwDx*2.26,gwDy*2.26);
        float gwNear=1.-smoothstep(.004,.033,faSpan);
        float gwRain=saturate(1.-State.z);
        float gwPocket=smoothstep(.14,.723,cavity);
        float gwLevel=p.z-(faSite.r*40.-4.);
        float gwMoist=gwRain*(.37+.63*smoothstep(.39,.74,gwBloom.g*.7+gwSalt.r*.3));
        float3 gwHue=float3(1.,1.,1.);
        float gwRough=0.,gwShine=0.;
        float2 gwNormal=float2(0.,0.);
        if(gwStone>.01)
        {
            float gwBand=1.-smoothstep(.18,1.64,max(0.,gwLevel)+gwBloom.b*.17);
            float gwLedge=saturate((.09+gwPocket*.89)*gwWall);
            float gwBreath=(gwBloom.r-.48)*.172+(gwSalt.g-.485)*.211;
            float gwSoot=saturate((gwSalt.r-.29)*1.34)*(.21+.79*gwLedge);
            float gwDry=1.-.53*gwMoist;
            float3 gwEfflorescence=float3(.133,.124,.096)*(smoothstep(.644,.817,gwSalt.g)*gwDry);
            float3 gwVariation=float3(1.,.89,.76)*gwBreath+gwEfflorescence;
            gwVariation-=float3(.152,.143,.13)*gwSoot+float3(.126,.095,.126)*gwBand*gwMoist;
            float gwChips=smoothstep(.67,.83,gwFine.g)*gwNear;
            gwHue+=gwStone*(gwVariation+.064+.087*gwChips);
            gwRough+=gwStone*(.11*gwSoot-.083*gwMoist+.041*gwChips);
            gwNormal+=gwStone*(gwFine.ba-.5)*gwNear*.161;
        }
        if(gwHardware>.01)
        {
            float2 gwScale=float2(1.079,.039);
            float4 gwLines=Grain.SampleGrad(GrainSampler,gwUv*gwScale,gwDx*gwScale,gwDy*gwScale);
            float gwPinholes=smoothstep(.713,.915,gwFine.g)*gwNear;
            float gwPolish=gwHardware*(1.-gwPocket)*saturate(.139+.72*gwNear);
            gwRough+=gwHardware*(.165*(gwSalt.r-.5)+.094*gwPocket-.057*gwMoist)+gwMetal*.147*gwPinholes;
            gwHue+=gwHardware*float3(.097,.104,.108)*(gwBloom.g-.55)+gwWood*float3(.262,.183,.116)*(gwLines.r-.49);
            gwHue-=gwMetal*float3(.128,.091,.042)*gwPinholes;
            gwShine+=.048*gwPolish;
            gwNormal+=gwHardware*(gwLines.ba-.5)*(.037+.096*gwWood)*gwNear;
        }
        if(gwGround>.01)
        {
            // Rainwater settles in shallow bowls and keeps texture on the raised aggregate.
            float gwHeight=dot(float3(.41,.45,.14),float3(gwBloom.r,gwSalt.g,gwFine.r));
            float gwFilm=gwRain*(1.-smoothstep(.304,.427,gwHeight+.07*gwPocket));
            float gwStoneDust=gwNear*(gwFine.g-.53);
            float gwPits=gwNear*smoothstep(.72,.917,gwFine.r);
            float gwPeaks=saturate(.49+gwStoneDust+.25*(gwSalt.r-.52));
            float gwSheen=gwHorizontal*(.96-.27*gwPocket)+gwAsphalt;
            gwHue+=gwGround*(.078+.124*(gwSalt.r-.45)+.24*gwStoneDust-.119*gwPits);
            gwHue*=1.-float3(.138,.116,.087)*gwFilm*gwSheen;
            gwRough+=gwGround*(.116*gwStoneDust+.133*gwPits-.062*gwMoist);
            gwRough+=gwFilm*gwSheen*(.102-Micro)*.728;
            gwShine+=gwGround*(gwMoist*.071+gwFilm*.057);
            gwNormal+=gwGround*(gwFine.ba-.5)*.166*gwNear*(1.-.68*gwFilm);
            Bump=normalize(lerp(Bump,float3(0.,0.,1.),gwArea*gwFilm*gwSheen*.612));
        }
        col*=lerp(1.,gwHue,gwMask);
        Micro=lerp(Micro,clamp(Micro+gwRough,.052,.96),gwMask);
        SpecPower+=gwShine*gwMask;
        Bump=normalize(Bump+float3(gwNormal*gwMask,0.));
    }
    #elif defined(TH_Glass)
        if(refId==257.||refId==111.)
        {
            float gwFrontal=(1.-smoothstep(.094,.568,fres))*gwArea;
            Alpha*=1.-.117*gwFrontal;
            SpecPower+=gwArea*.042;
        }
    #endif
