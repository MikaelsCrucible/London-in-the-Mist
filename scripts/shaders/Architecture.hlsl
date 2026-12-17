// First edition: weathering in world metres. Alpha is zero outside both survey corridors.
// Gradients come from unwrapped world position, including at corners and shared instanced bays.
#if defined(TH_Solid) || defined(TH_Fabric) || defined(TH_Sash) || defined(TH_Glass)
{
    const float2 faUV=(p.yx+float2(2240.,2520.))*(1./4480.);
    float4 faSite=Texture2DSampleLevel(Frontage,FrontageSampler,saturate(faUV),0);
    float3 faX=ddx(p),faY=ddy(p);
    float faSpan=sqrt(max(dot(faX,faX),dot(faY,faY)));
    float faWeight=faSite.a*(1.-smoothstep(.047,.21,faSpan));
    #if defined(TH_Glass)
        float3 faN=SurfaceN;
        faWeight*=float(refId==257);
    #else
        float3 faN=Outward;
    #endif
    float faMetal=0.,faAshlar=0.,faBrick=0.,faWood=0.;
    #if defined(TH_Solid)
        faMetal=float(refId==49||refId==34||refId==232||refId==155||refId==226||refId==63||refId==357||refId==458||refId==344||refId==246);
        faAshlar=float(refId==131||refId==70||refId==401||refId==328);
        faWood=float(refId==358||refId==394);
        faWeight*=saturate(faMetal+faAshlar+faWood);
    #elif defined(TH_Fabric)
        faAshlar=float(idx==9||idx==7||idx==10);
        faBrick=float(idx==8||idx==2);
        faWeight*=saturate(faBrick+faAshlar)*(1.-step(875.,Key.y));
    #endif
    [branch] if(faWeight>.001)
    {
        float faWall=1.-smoothstep(.21,.73,abs(faN.z));
        float faScale=step(abs(faN.x),abs(faN.y));
        float3 faAlong=lerp(float3(.164,1.,0.),float3(1.,-.127,0.),faScale);
        float3 faUp=lerp(float3(-faAlong.y,faAlong.x,.04),float3(0.,0.,1.),faWall);
        float2 faAt=float2(dot(p,faAlong),dot(p,faUp));
        float2 faDx=float2(dot(faX,faAlong),dot(faX,faUp));
        float2 faDy=float2(dot(faY,faAlong),dot(faY,faUp));
        float2 faStreak=float2(.082,.0032);
        float4 faRun=Grain.SampleGrad(GrainSampler,faAt*faStreak,faDx*faStreak,faDy*faStreak);
        float4 faSalt=Grain.SampleGrad(GrainSampler,faAt*.49,faDx*.49,faDy*.49);
        float faFine=1.-smoothstep(.006,.031,faSpan);
        float faHeight=p.z-(40.*faSite.r-4.);
        float faShelter=smoothstep(.25,.82,cavity);
        float faRain=saturate(1.-State.z);
        float faTrack=smoothstep(.53,.82,faRun.g+.117*(faRun.r-.5));
        #if defined(TH_Sash) || defined(TH_Glass)
            // Low-contrast residue on exposed glazing. Let the plate reflection
            // and shop interiors already evaluated above remain the dominant signals.
            float faRim=0.;
            #if defined(TH_Sash)
                float2 faFrame=min(qs,1.-qs);
                faRim=1.-smoothstep(.012,.087,min(faFrame.x,faFrame.y));
            #endif
            float faFilm=(faRain*(.16+.77*faTrack)+.32*faRim)*(1.-.71*faShelter);
            float faPearl=smoothstep(.689,.838,faSalt.g+.085*faRun.g)*faFine*faRain;
            float faDrop=faWeight*(faFilm+.73*faPearl);
            Micro+=faDrop*.074;
            col*=1.-faDrop*float3(.046,.029,.013);
            Bump=normalize(Bump+float3(faWeight*(.022*faFilm*(faRun.ba-.5)+.155*faPearl*(faSalt.ba-.5)),0.));
            #if defined(TH_Glass)
                Alpha+=faDrop*(1.-Alpha)*(.024+.032*fres);
            #endif
        #else
            float4 faWash=Grain.SampleGrad(GrainSampler,faAt*.0153,faDx*.0153,faDy*.0153);
            float faGround=(1.-smoothstep(.07,.75,.91*faHeight+.32*(faWash.g-.5)+.13*(faRun.r-.5)))
                         *smoothstep(-.66,-.18,faHeight)*(1.-smoothstep(.39,.92,faSite.g));
            float faSoot=faWall*(.29+.71*faShelter)*faTrack;
            float faPore=(faSalt.g-.49)*faFine;
            float faExposed=saturate(.53+.42*max(faN.z,0.)+.33*faTrack-.51*faShelter);
            float faDamp=faRain*faExposed;
            float faStone=faAshlar+faBrick;
            float faAbsorb=faDamp*(.067+.192*faGround+.096*faSoot);
            float faFox=(faWash.r-.51)*.273+(faWash.g-.49)*.127;
            // Warmer heterogeneous stock brick, chalky limestone, sheltered soot
            // deposits and a damp splash line which follows the surveyed local floor.
            float3 faHue=lerp(float3(.89,.96,1.09),float3(.87,1.18,1.34),faBrick);
            float3 faTone=1.+faHue*(faFox+.103*faPore)-float3(.104,.093,.084)*faSoot;
            faTone*=1.-faAbsorb-float3(.051,.041,.058)*faGround;
            float faTarnish=(.16+.63*faShelter)*smoothstep(.55,.76,faRun.r+.19*faPore);
            float3 faAlloy=1.+float3(.117,.143,.148)*(faWash.g-.5)-float3(.193,.127,.08)*faTarnish;
            float3 faGrain=1.+float3(.23,.32,.37)*(faRun.g-.5)-faDamp*.049;
            col*=1.+faWeight*(faStone*(faTone-1.)+faMetal*(faAlloy-1.)+faWood*(faGrain-1.));
            float faWear=.061*(faRun.g-.49)+.142*faPore+.027*faGround;
            float faRough=Micro+faWear+.119*faMetal*faTarnish-faDamp*(.16*Micro+.04*faWood);
            Micro=lerp(Micro,clamp(faRough,.052,.944),faWeight);
            SpecPower+=faWeight*(.043*faDamp-.021*faTarnish);
            float2 faRelief=.072*(faSalt.ba-.5)*faFine+.018*(faRun.ba-.5);
            Bump=normalize(Bump+float3(faWeight*faRelief*(.44+.63*faStone),0.));
        #endif
    }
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
    // Small-object joinery, version 1. UV0 metres, UV1.y negative private material tag,
    // UV2 colour chip + hemispherical coverage measured with the object assembled.
    #if defined(TH_Solid)
    float2 ftDx=ddx(Coord),ftDy=ddy(Coord);
    [branch] if(Key.y < -3.75 && Key.y > -19.0)
    {
        float ftKind=floor(.016-Key.y)-4.;
        float ftH=saturate((-Key.y-ftKind-4.)*1.48837);
        float ftOpen=1.-saturate(Patina.y);
        float ftEnd=step(.65,faN.z);
        float ftChip=max(2048.,Patina.x);
        float ftLog=clamp(floor(log2(ftChip+.25)),11.,14.);
        float ftCode=(ftLog-11.)*1024. + round(ftChip*exp2(10.-ftLog))-1024.;
        float3 ftPig=pow(max(.027,fmod(floor(ftCode*float3(.00390625,.0625,1.)),16.)*(1./15.)),2.2);
        float3 ftBase=Patina.x>2047.5?ftPig:bc.rgb;
        float ftOak=float(ftKind==0.||ftKind==8.);
        float ftLacquer=float(ftKind==1.||ftKind==6.);
        float ftBody=float(ftKind==3.||ftKind==12.);
        float ftGold=float(ftKind==4.);
        float ftBright=float(ftKind==5.||ftKind==11.);
        float ftPaint=float(ftKind==6.);
        float ftTimber=ftOak+ftLacquer;
        float ftIron=float(ftKind==2.);
        float ftWoven=float(ftKind==9.||ftKind==13.);
        float ftLamp=float(ftKind==10.);
        float ftScale=lerp(.81,.443,ftTimber);
        float2 ftFreq=float2(ftScale,ftScale);
        if(ftKind==0.)ftFreq.y=.771;
        if(ftKind==8.)ftFreq=float2(.338,.40);
        if(ftKind==6.)ftFreq=float2(.786,.813);
        if(ftKind==7.)ftFreq=float2(2.7,2.7);
        if(ftKind==9.)ftFreq=float2(3.4,3.4);
        float2 ftOffset=float2(saturate(ftLacquer+ftBody+ftBright),1.-ftTimber);
        float2 ftUV=.5*ftOffset+.005+.49*frac(Coord*ftFreq+float2(.486,.523));
        float4 ftAR=FinishAR.SampleGrad(FinishARSampler,ftUV,ftDx*ftFreq*.49,ftDy*ftFreq*.49);
        float4 ftN=FinishN.SampleGrad(FinishNSampler,ftUV,ftDx*ftFreq*.49,ftDy*ftFreq*.49);
        float4 ftFine=Grain.SampleGrad(GrainSampler,Coord*3.961,ftDx*3.961,ftDy*3.961);
        float4 ftBloom=Grain.SampleGrad(GrainSampler,Coord*float2(.59,.167),ftDx*float2(.59,.167),ftDy*float2(.59,.167));
        float ftFineV=(ftFine.r-.5);
        float ftPatch=ftBloom.g-.5;
        float ftL=ftN.a-lerp(lerp(.184,.286,ftOffset.x),lerp(.302,.243,ftOffset.x),ftTimber);
        float ftA=ftAR.a-lerp(lerp(.729,.655,ftOffset.x),lerp(.651,.31,ftOffset.x),ftTimber);
        float ftWet=saturate(1.-State.z)*(.14+.86*saturate(faN.z))*(.42+.58*ftOpen);
        float ftMud=(1.-smoothstep(.009,.24+ftPatch*.119,ftH))*(.63+.68*ftFineV);
        float ftExposed=smoothstep(.65,.95,ftOpen);
        float ftWear=smoothstep(.009,.124,ftL+.165*ftPatch+.06*ftFineV)*ftExposed;
        float ftStrength=1.-smoothstep(.052,.23,faSpan);
        float ftPits=saturate((1.-ftN.b)-.019);
        float ftSpray=saturate(.6+ftPatch*.91+ftL*2.194);
        float ftKnurls=lerp(.228,.61,ftIron+ftGold);
        float ftR=.463;
        float ftMetal=.0;
        float ftSpec=.438;
        float ftRelief=.44;
        float ftValue=1.0;
        [branch] if(ftKind==0.||ftKind==1.||ftKind==8.)
        {
            // Horizontal open pore timber, greyed on top where the oil has weathered off.
            float3 ftOld=float3(.165,.102,.061);
            ftBase=lerp(ftOld,ftBase,.216);
            if(ftKind==1.)ftBase=lerp(ftBase,float3(.238,.124,.056),.847);
            if(ftKind==8.)ftBase=float3(.102,.064,.041);
            ftBase*=clamp(.32+ftAR.rgb*float3(5.1,8.27,10.18),.381,1.797);
            ftBase=lerp(ftBase,float3(.185,.155,.116),.36*ftWear+.12*ftEnd);
            ftR=ftOak>.5?.596:.422;
            ftRelief=.647;
            ftValue=.77+ftL*1.28+ftFineV*.168+ftPatch*.254;
            ftSpec=.403;
        }
        else if(ftIron>.5)
        {
            // Exposed cast iron shows through an uneven near-black enamel.
            ftBase=lerp(ftBase,float3(.020,.022,.023),.318);
            ftBase+=float3(.053,.047,.038)*ftWear;
            ftBase=lerp(ftBase,float3(.085,.035,.012),ftMud*ftSpray*.215);
            ftMetal=.18+.45*ftWear;
            ftR=.446-.13*ftWear;
            ftRelief=.647;
            ftValue=.96+2.02*ftL+.244*ftFineV;
        }
        else if(ftBody>.5)
        {
            // Baked enamel is dielectric. Keep most metal below the primer and dirt.
            ftValue=.931+1.011*ftL+.096*ftFineV+.09*ftPatch;
            ftR=ftKind==3.?.353:.197;
            ftRelief=ftKind==3.?.166:.059;
            ftSpec=.473;
            ftMetal=ftKind==3.?.012:.213;
            ftBase+=float3(.011,.009,.007)*ftWear;
        }
        else if(ftGold+ftBright>.5)
        {
            float ftTarnish=saturate(.115+(1.-ftOpen)*.931-2.72*ftL+.254*ftPatch);
            if(ftGold>.5)
            {
                ftBase=lerp(float3(.698,.404,.121),float3(.283,.121,.031),ftTarnish);
                if(refId==356.)ftBase*=float3(.932,.815,.72);
                ftBase=lerp(ftBase,float3(.071,.085,.041),smoothstep(.75,.991,ftTarnish)*.66);
            }
            else ftBase=lerp(max(ftBase,float3(.412,.407,.391)),float3(.119,.126,.131),ftTarnish*.41);
            ftMetal=.941-.268*ftTarnish;
            ftSpec=.521;
            ftR=.187+.214*ftTarnish+.067*ftGold;
            ftRelief=.158+.132*ftGold;
            ftValue=.991+ftL*1.72+ftFineV*.173;
        }
        else if(ftPaint>.5)
        {
            // Varnished and repoussé surfaces use a quieter version of the wood grain.
            ftBase=lerp(ftBase,dot(ftBase,float3(.213,.715,.072)).xxx,.071);
            ftBase*=float3(.904,.858,.799);
            ftBase=lerp(ftBase,float3(.243,.139,.066),ftWear*.082);
            ftValue=.98+1.807*ftL+.131*ftFineV+.117*ftPatch;
            ftR=.402-.084*ftExposed;
            ftSpec=.415;
            ftRelief=.236;
        }
        else if(ftKind==7.)
        {
            ftBase=max(.011,ftBase*.734);
            ftValue=.863+1.474*ftL+ftFineV*.205;
            ftR=.677;
            ftRelief=.34;
            ftSpec=.291;
        }
        else if(ftWoven>.5)
        {
            ftValue=.946+.926*ftL+ftFineV*.19;
            ftSpec=.272;ftRelief=.294;ftR=.746;
        }
        else if(ftLamp>.5)
        {
            ftR=.096;
            ftSpec=.491;
            ftRelief=.025;
            Emit*=float3(.815,.634,.482);
        }
        float ftRh=ftA*(.297+.422*ftTimber+.217*ftIron)+.087*ftFineV+.093*ftPatch;
        float ftOx=ftMud*(.57+.48*ftSpray)*(1.-ftLamp);
        col=ftBase*clamp(ftValue,.271,1.932);
        col=lerp(col,float3(.046,.032,.023),ftOx*(.273+.12*ftBody));
        col*=1.-ftPits*(.261+.411*ftTimber);
        col*=1.-ftWet*(.066+.118*ftTimber);
        float ftShade=1.-ftOpen;
        col*=1.-ftShade*(.414+.117*ftShade)*(1.-ftLamp);
        Shine=saturate(ftMetal-.197*ftOx);
        Micro=clamp(ftR+ftRh*ftStrength+.143*ftOx+.077*ftShade,.108,.896);
        Micro=lerp(Micro,.116,saturate(ftWet*(.732-.391*ftWoven)*(.874+.672*ftFineV)));
        SpecPower=ftSpec;
        Occlusion=(1.-ftPits*.36)*(1.-.742*ftShade);
        float2 ftBump=(ftN.rg*2.-1.)*ftRelief+(ftFine.ba-.5)*(.059+.118*ftIron+.175*ftWoven);
        Bump=normalize(float3(ftBump*ftStrength*(1.-.413*ftWet),1.));
    }
    #endif
    #if defined(TH_Fabric) || defined(TH_Solid)
    // Contact penumbra immediately below the two static pitch footprints, resolved in survey metres.
    [branch] if(abs(p.x-110.)<13. && abs(p.y-168.5)<6.3 && abs(p.z-5.1)<.119 && faN.z>.71 && Key.y> -2.)
    {
        float2 ftVan=p.yx-float2(168.78029,103.78464);
        float2 ftLocal=float2(dot(ftVan,float2(-.196056,-.980593)),dot(ftVan,float2(.980593,-.196056)));
        float2 ftRect=abs(ftLocal)-float2(1.77,.55);
        float ftSkirt=1.-smoothstep(-.32,1.04,max(ftRect.x,ftRect.y));
        float ftTyre=1.-smoothstep(.061,.32,length(abs(ftLocal)-float2(1.402,.892)));
        float ftBaseR=length(p.yx-float2(168.331148,116.819978));
        float ftRide=(1.-smoothstep(3.94,4.68,ftBaseR))*.45+(1.-smoothstep(4.11,4.27,ftBaseR))*.42;
        float ftUmbra=saturate(ftRide+.5*ftSkirt+.39*ftTyre);
        col*=1.-.487*ftUmbra;
        Occlusion*=1.-.678*ftUmbra;
    }
    #endif
    // Green-area ground. Site.r is kerb distance, g is the root patch, b water capacity, a tree penumbra.
    // Unlike the general city film the local water line is linked to the elevations used by camber.py.
    #if defined(TH_Fabric) || defined(TH_Solid)
    float gpGround=0.;
    float gpPaint=0.;
    #if defined(TH_Fabric)
        float gpRoad=float(refId==303.);
        float gpTurf=float(refId==158.);
        float gpGravel=gpTurf*float(Key.y>87.8&&Key.y<88.2);
        gpGround=float(refId==249.||refId==102.||refId==320.||refId==157.||refId==303.||refId==158.||refId==348.);
    #else
        float gpTurf=0.;
        float gpGravel=0.;
        float gpRoad=0.;
        gpPaint=float(refId==352.||refId==494.||refId==496.);
        gpGround=max(gpPaint,float(refId==161.));
    #endif
    float gpArea=gpGround*faSite.b*smoothstep(.713,.94,faN.z)*lerp(1.-smoothstep(.139,.571,faSpan),1.-smoothstep(1.1,3.6,faSpan),gpTurf);
    float2 gpAt=(p.yx+640.)*(1./1024.);
    [branch] if(gpArea>.002 && p.z<12.9 && p.z>1.28)
    {
        float4 gpField=Texture2DSampleLevel(GroundPlan,GroundPlanSampler,saturate(gpAt),0);
        // Bridge the tiny cutouts around parade fixtures where the existing paving still shows.
        gpGravel=max(gpGravel,(1.-gpRoad)*smoothstep(.788,.956,gpField.g));
        gpTurf=max(gpTurf,gpGravel);
        float gpClose=1.-smoothstep(.0013,.0148,faSpan);
        float gpMid=1.-smoothstep(.021,.151,faSpan);
        float gpAlong=gpField.r*5.;
        float gpSide=1.-smoothstep(.027,.847,gpAlong);
        float gpWheel=1.-smoothstep(.099,.338,min(abs(gpAlong-.978),abs(gpAlong-2.549)));
        float gpUnderTree=gpField.a;
        float gpSoil=(1.-gpGravel)*smoothstep(.121,.441,gpField.g)*(1.-smoothstep(.51,.72,gpField.g));
        float gpWet=saturate(Pond.x);
        float gpAbsorb=1.-gpTurf*.784;
        float gpRain=saturate(Pond.y);
        float2 gpU=p.xy+float2(.178*p.y,-.178*p.x);
        float2 gpX=faX.xy+float2(.178*faX.y,-.178*faX.x);
        float2 gpY=faY.xy+float2(.178*faY.y,-.178*faY.x);
        float4 gpCloud=Grain.SampleGrad(GrainSampler,gpU*.093,gpX*.093,gpY*.093);
        float4 gpFlood=Grain.SampleGrad(GrainSampler,gpU*.691,gpX*.691,gpY*.691);
        float4 gpDirt=Grain.SampleGrad(GrainSampler,gpU*4.83,gpX*4.83,gpY*4.83);
        float gpMulch=gpSoil*smoothstep(.09,.35,gpField.g+gpFlood.y*.174);
        float gpRoadVal=1.;
        float gpDry=.667;
        float gpReflect=.401;
        float3 gpCol=col;
        float2 gpN=Bump.xy;
        float gpCell=gpField.b+(gpFlood.x-.5)*.26+(gpDirt.y-.5)*.086*gpMid+(gpCloud.y-.5)*.147;
        float gpWater=smoothstep(.968-gpWet*.427,1.044-gpWet*.427,gpCell)*smoothstep(.073,.377,gpWet);
        float gpDamp=smoothstep(.636-gpWet*.531,.914-gpWet*.43,gpCell)*smoothstep(.018,.237,gpWet);
        float gpRivulet=smoothstep(.835-gpWet*.401,.99-gpWet*.411,gpCell)*smoothstep(.067,.55,gpWet);
        #if defined(TH_Fabric)
        float2 gpQuad=float2(gpGravel,gpTurf-gpGravel);
        
        float gpFreq=lerp(.57,.336,gpTurf);
        float2 gpTx=.5*gpQuad+.005+.49*frac(gpU*gpFreq);
        float4 gpR=SwardAR.SampleGrad(SwardARSampler,gpTx,gpX*.49*gpFreq,gpY*.49*gpFreq);
        float4 gpB=SwardN.SampleGrad(SwardNSampler,gpTx,gpX*.49*gpFreq,gpY*.49*gpFreq);
        float gpPeak=gpB.a-.227;
        float gpGrain=gpDirt.r-.5;
        float gpPits=.64-gpB.b;
        float gpLichen=gpFlood.g-.5;
        gpWater=lerp(gpWater,smoothstep(.968-gpWet*.427,1.044-gpWet*.427,gpCell+.022*gpPits-.097*gpPeak)*smoothstep(.073,.377,gpWet),gpMid);
        [branch] if(gpRoad>.5)
        {
            // Angular aggregate, polished wheels, capillary darkening, old binder and patchwork.
            float gpChip=gpPeak*2.942-gpPits*.234+gpGrain*.249;
            float gpDust=gpSide*smoothstep(.211,.816,gpFlood.g+.24*gpGrain);
            float gpPatch=smoothstep(.492,.537,gpCloud.g+gpLichen*.153);
            float gpTar=.053+.014*(gpCloud.r-.38)+.016*(gpFlood.r-.53)+.010*gpPatch;
            float3 gpBase=float3(.959,.998,1.018)*gpTar;
            gpBase=lerp(gpBase,gpR.rgb*float3(.761,1.072,1.368),.144);
            gpBase*=clamp(1.+gpChip*.88*gpMid+(gpCloud.g-.53)*.274,.341,1.967);
            gpBase=lerp(gpBase,float3(.149,.126,.089),gpDust*.218);
            gpRoadVal=1.+.093*gpSide-.107*gpWheel-.193*gpPatch;
            gpCol=lerp(col,gpBase,.831)*gpRoadVal;
            gpN=gpN*.417+(gpB.rg*2.-1.)*.434*gpMid+(gpDirt.ba-.5)*.105;
            gpDry=clamp(.749+.08*gpPits+.153*gpGrain-.092*gpWheel-.046*gpPatch,.511,.925);
            gpReflect=.347;
        }
        else if(gpTurf>.5)
        {
            float gpFade=gpB.b-.828;
            float gpFibres=gpB.a-.239;
            float gpLight=saturate(.476+(gpCloud.g-.52)*.618+gpLichen*.252+gpFibres*.842);
            float3 gpLawn=lerp(float3(.06,.08,.022),float3(.146,.189,.06),gpLight);
            gpLawn*=clamp(.984+gpFibres*2.014+gpFade*.593+gpGrain*.165,.464,1.629);
            // Vary the cut and lay of the grass at the scale of individual shoots.
            float2 gpBent=float2(gpU.x*.753+gpU.y*.658,gpU.y*.753-gpU.x*.658);
            float2 gpDx=float2(gpX.x*.753+gpX.y*.658,gpX.y*.753-gpX.x*.658);
            float2 gpDy=float2(gpY.x*.753+gpY.y*.658,gpY.y*.753-gpY.x*.658);
            float2 gpCutUV=float2(.005,.505)+.49*frac(gpBent*float2(1.18,.725));
            float4 gpCut=SwardN.SampleGrad(SwardNSampler,gpCutUV,gpDx*float2(.578,.355),gpDy*float2(.578,.355));
            gpLawn*=clamp(1.+gpMid*((gpCut.a-.24)*2.1+(gpCut.b-.86)*.378),.561,1.477);
            gpLawn=lerp(gpLawn,gpR.rgb*float3(1.173,2.23,4.349),.158);
            float gpStripe=sin(dot(p.xy,float2(.627,-.861))*1.573);
            gpLawn*=1.+.029*gpStripe;
            gpLawn=lerp(gpLawn,float3(.118,.094,.047),saturate(.057+.914*gpMulch+gpUnderTree*.297));
            float3 gpStone=float3(.304,.24,.154)*clamp((gpB.a-.395)*1.688+(gpB.b-.689)*.194+.971,.583,1.55);
            gpStone*=1.+.164*gpLichen+.165*(gpCloud.g-.5);
            gpCol=lerp(gpLawn,gpStone,gpGravel);
            gpN=(gpB.rg*2.-1.)*(.53+.117*gpGravel)*gpMid+(gpDirt.ba-.5)*.216;
            gpDry=clamp(gpR.a-.033,.628,.925);
            gpWater*=.054*gpGravel;
            gpRivulet*=.072*gpGravel;
            gpDamp*=.322;
            gpN+=(gpCut.rg*2.-1.)*.315*gpMid*(1.-gpGravel);
            gpReflect=lerp(.199,.225,gpGravel);
            // Horse Guards Parade. Local coordinates follow the measured compacted path.
            // The dispersed aggregate and fine wet deposits share the same terrain mask
            // and water controls. There is no effect on the paving outside this surface.
            [branch] if (gpGravel>.001)
            {
                float2 muLocal=p.yx-float2(-493.25,73.54);
                float2 muA=float2(dot(muLocal,float2(.9740,.2267)),dot(muLocal,float2(-.2267,.9740)));
                float muFoot=muA.y+1.641+.36*sin(.114*muA.x)+.184*(gpCloud.g-.5);
                float muWay=1.-smoothstep(.76,2.67+.37*gpLichen,abs(muFoot));
                // A pair of shallow ruts, one almost buried, and two broad turning arcs.
                float muWarp=.19*(gpCloud.r-.5)+.038*gpLichen;
                float muX=muA.y-2.53+.0136*muA.x+.00136*muA.x*muA.x+muWarp;
                float muPair=abs(abs(muX)-.776);
                float muRing=length((muA-float2(11.189,-34.77))*float2(.748,1.))+muWarp;
                float muEdge=abs(abs(muRing-29.378)-.833);
                float muSpin=abs(abs(length((muA-float2(-36.71,33.497))*float2(1.,.877))-32.893)-.821);
                float muTraffic=saturate(.638+.39*gpCloud.r+.85*gpLichen-.93*gpPits);
                float muFade=smoothstep(.0,.71,muTraffic);
                float muTurn=1.-smoothstep(.056,.249,muEdge);
                float muLine=1.-smoothstep(.032,.166,muPair);
                float muSkid=max(.56*muTurn,.397*(1.-smoothstep(.084,.212,muSpin)))+.523*muLine;
                float muTrace=muFade*saturate(muSkid+.332*muWay);
                float muCones=sin(muPair*107.)*(1.-smoothstep(.041,.169,muPair))*.034*gpClose*muFade;
                float2 muScale=float2(2.514,1.668);
                float2 muU=.005+.49*frac((p.xy+float2(.212*p.y,-.212*p.x))*muScale)+float2(.5,0.);
                float4 muCoarse=SwardN.SampleGrad(SwardNSampler,muU,
                    (faX.xy+float2(.212*faX.y,-.212*faX.x))*muScale*.49,(faY.xy+float2(.212*faY.y,-.212*faY.x))*muScale*.49);
                float muGrain=clamp(.68*(gpB.a-.386)+1.392*(muCoarse.a-.395)+.41*(muCoarse.b-.706)+.268*gpGrain,-.522,.514);
                float muMatrix=saturate(.514+.713*(gpCloud.r-.5)+.329*gpLichen+.77*muGrain*gpMid);
                float3 muBase=lerp(float3(.152,.081,.039),float3(.361,.241,.134),muMatrix);
                float muShingle=smoothstep(.38,.71,muMatrix+.15*gpGrain+.28*(gpB.b-.622));
                muBase=lerp(muBase,float3(.446,.391,.293),muShingle*(.215+.187*gpMid));
                muBase*=clamp(1.+muGrain*(.834+.52*gpMid)+gpLichen*.449+(gpCloud.g-.463)*.287,.447,1.738);
                muBase*=1.-.242*muTrace+muCones;
                muBase=lerp(muBase,float3(.289,.246,.201),.223*muWay*muTraffic);
                gpCol=lerp(gpCol,muBase,gpGravel);
                gpN=lerp(gpN,gpN*1.12+(.486-.146*muWay)*(muCoarse.rg*2.-1.)*gpMid,gpGravel);
                float muPocket=.249+.611*gpField.b+.151*muTrace+.259*(gpCloud.g-.51)-.093*muGrain*gpMid+.124*gpLichen;
                float muSoak=smoothstep(.753-.389*gpWet,.864-.323*gpWet,muPocket)*smoothstep(.086,.42,gpWet);
                float muFill=smoothstep(.961-.379*gpWet,1.045-.411*gpWet,muPocket)*smoothstep(.186,.712,gpWet);
                gpWater=lerp(gpWater,muFill,gpGravel);
                gpRivulet=lerp(gpRivulet,muSoak*.48,gpGravel);
                gpDamp=lerp(gpDamp,muSoak,gpGravel);
                gpReflect=lerp(gpReflect,.266+.147*muSoak,gpGravel);
            }
        }
        else
        {
            // Retain the measured kerb profiles and historic joints, then add local grit and weather stains.
            float gpChalk=gpFlood.g-.53;
            float gpWorn=gpCloud.r-.51;
            gpCol=col*(1.02+gpChalk*.163+gpWorn*.309+gpGrain*.195+gpPeak*.624*gpMid);
            gpCol*=1.-.134*smoothstep(.65,.846,gpDirt.x)*gpClose;
            gpCol+=float3(.007,.004,.001)*gpChalk;
            gpN=gpN*.971+(gpB.rg*2.-1.)*.152*gpMid+gpClose*.118*(gpDirt.ba-.5);
            gpDry=clamp(Micro+.256+.138*gpChalk+.115*gpGrain,.465,.814);
            gpReflect=.394;
            // The small coursed granite setts on the inland side of the promenade.
            // No interference with river flags, perimeter kerbs or the County Hall forecourt.
            float2 jgAt=p.yx;
            float jgLeft=max(142.121+.155*jgAt.y,141.16+.236*jgAt.y);
            float jgRight= min(226.5,188.75+.71*(jgAt.y+27.));
            float jgNear=min(jgAt.x-jgLeft,jgRight-jgAt.x);
            float jgTrim=min(jgNear,min(86.-jgAt.y,jgAt.y+46.35));
            [branch] if(jgTrim>0. && p.z<5.93 && p.z>4.8 && (refId==102.||refId==249.||refId==320.||refId==157.))
            {
                // Small alternating runs, laid across the main paths. A width based
                // on precomputed derivatives keeps the grout quiet in motion.
                float2 jgCourse=float2(.9736*jgAt.x+.2283*jgAt.y,-.2283*jgAt.x+.9736*jgAt.y);
                jgCourse+=float2(.0017,.0011)*(gpDirt.xy-.5);
                float2 jgScale=float2(.158,.112);
                float2 jgCell=jgCourse/jgScale;
                jgCell.x+=frac(.5*floor(jgCell.y));
                float2 jgIndex=floor(jgCell);
                float3 jgJitter=frac(float3(jgIndex.xyx)*float3(.1031,.1089,.0973));
                jgJitter+=dot(jgJitter,jgJitter.yzx+33.33);
                float jgTone=frac((jgJitter.x+jgJitter.y)*jgJitter.z)-.5;
                float2 jgPos=frac(jgCell)-.5;
                float2 jgFace=(.5-abs(jgPos))*jgScale;
                float jgEdge=min(jgFace.x,jgFace.y)-.00085*gpGrain;
                float jgFilter=max(length(faX.xy),length(faY.xy));
                float jgMip=1.-smoothstep(.007,.063,jgFilter);
                float jgHalf=min(.009,.00086+.437*jgFilter);
                float jgJoint=1.-smoothstep(.00283-jgHalf,.00283+jgHalf,jgEdge);
                float jgBevel=1.-smoothstep(.0021,.0063+jgHalf,jgEdge);
                float3 jgPorphyry=lerp(float3(.218,.21,.197),float3(.293,.273,.244),saturate(.5+jgTone*.874*jgMip+.263*gpWorn));
                float3 jgStone=jgPorphyry*(.868+.412*gpChalk+.251*gpWorn+.246*gpGrain+.328*gpPeak*gpMid);
                jgStone*=1.-.582*lerp(.072,jgJoint,jgMip);
                jgStone*=1.-.179*smoothstep(.647,.826,gpDirt.x)*gpClose;
                float2 jgSlope=sign(jgPos)*(jgFace.x<jgFace.y?float2(1.,0.):float2(0.,1.));
                float jgApply=smoothstep(.0,1.845,jgTrim);
                gpCol=lerp(gpCol,jgStone,jgApply*.937);
                gpN=lerp(gpN,.39*gpN+.208*(gpDirt.ba-.5)*gpMid+.146*jgSlope*jgBevel*jgMip,jgApply);
                gpDry=lerp(gpDry,.628+.173*gpGrain+.095*jgTone*jgMip,jgApply);
                gpWater=lerp(gpWater,saturate(gpWater*(1.-.085*jgTone*jgMip)+.26*jgJoint*jgMip*gpDamp),jgApply);
            }

        }
        #else
            if(gpPaint>.5)
            {
                float gpFlecks=smoothstep(.493,.776,gpDirt.g+.179*(gpCloud.g-.49));
                float gpPeel=smoothstep(.613,.81,gpDirt.x+.34*(gpFlood.g-.5)+.083*gpWheel);
                float gpUse=.12+.253*gpWheel+.183*gpSide;
                gpCol*=.897+.164*(gpCloud.g-.49)-.149*gpFlecks;
                gpCol=lerp(gpCol,float3(.067,.069,.071),gpPeel*gpUse*.948);
                gpN=(gpDirt.ba-.5)*.249*gpMid;
                gpWater*=.537;
                gpDry=.646+.142*gpFlecks;
            }
            else
            {
                gpWater=0.;
                gpDamp*=.372;
                gpCol*=.814;
            }
        #endif
        gpCol=lerp(gpCol,float3(.064,.043,.023)*(.737+.482*gpFlood.r),gpMulch*.467);
        gpWater*=1.-gpMulch*.98;
        gpCol*=1.-gpUnderTree*(.512-.045*gpDirt.g);
        gpCol*=1.-gpWet*(.06+.066*(1.-gpTurf));
        gpCol*=1.-gpDamp*(.163+.11*gpRoad)-.19*gpWater;
        gpCol*=1.-gpRivulet*.071;
        float gpRough=lerp(gpDry,max(.192,gpDry-.326),gpDamp);
        gpRough=lerp(gpRough,.149+.097*gpFlood.r,gpRivulet);
        gpRough=lerp(gpRough,.054+.033*gpFlood.r+.011*gpRain,gpWater);
        gpRough=max(gpRough,.429*gpTurf*(1.-gpGravel*gpWater));
        float2 gpSmall=gpN*(1.-.258*gpDamp);
        gpSmall*=1.-gpWater*.947;
        // Two independent sequences of small, expanding impact rings. Derivatives are fixed at the surface.
        [branch] if(gpRain>.005 && gpDamp>.03 && gpMid>.01 && (gpTurf-gpGravel)<.5)
        {
            float2 gpDelta=float2(0.,0.);
            [unroll]for(int gpI=0;gpI<2;gpI++)
            {
                float2 gpPick=p.xy*(gpI==0?3.847:5.17)+float2(14.4,24.7)*gpI;
                float2 gpKey=floor(gpPick);
                float3 gpHash=frac(float3(gpKey.xyx)*float3(.11369,.13787,.10987));
                gpHash+=dot(gpHash,gpHash.yzx+31.19);
                gpHash=frac((gpHash.xxy+gpHash.yzz)*gpHash.zyx);
                float gpAge=frac(gpHash.z+(1.07+gpHash.x*1.419)*State.x);
                float2 gpDif=frac(gpPick)-(.29+gpHash.xy*.42);
                float gpDist=length(gpDif);
                float gpFront=gpDist-(gpAge*.296+.019);
                float gpBand=sin(gpFront*77.)*exp(-436.*gpFront*gpFront)*(1.-gpAge);
                gpDelta+=gpDif/max(.019,gpDist)*gpBand;
            }
            gpSmall+=gpDelta*gpRain*(.038+.092*gpWater)*gpMid;
        }
        col=lerp(col,max(.002,gpCol),gpArea);
        Occlusion*=1.-gpUnderTree*gpArea*.487;
        Micro=lerp(Micro,gpRough,gpArea);
        SpecPower=lerp(SpecPower,lerp(gpReflect,.326,gpWater),gpArea);
        Shine=lerp(Shine,.0,gpArea);
        Bump=normalize(lerp(Bump,normalize(float3(gpSmall,1.)),gpArea));
    }
    #endif

}
#endif

// A wet film on the original thin puddle meshes. The colour layer underneath
// supplies the continuous water line, so there is never a dry-weather decal.
#if defined(TH_Pool)
{
    float4 rpBed=Texture2DSampleLevel(GroundPlan,GroundPlanSampler,saturate((p.yx+640.)/1024.),0);
    float rpArea=Texture2DSampleLevel(Frontage,FrontageSampler,saturate((p.yx+float2(2240.,2520.))/4480.),0).b;
    float rpWet=smoothstep(.107,.778,Pond.x);
    float rpShore=smoothstep(.333,.79,rpBed.b+.15*(flakes.x-.5));
    Alpha=lerp(Alpha,saturate((.154+.568*fres)*rpWet*rpShore*(1.-smoothstep(.756,.913,rpBed.g))),rpArea);
    float2 rpDrift=p.xy*1.462+float2(.07,-.23)*State.x;
    float4 rpWind=Texture2DSample(Grain,GrainSampler,rpDrift);
    Bump=normalize(Bump+float3(rpWind.ba-.5,0.)*rpArea*Pond.y*.046);
    Micro+=rpArea*Pond.y*.031;
}
#endif

// The actor reuses the original head UVs. Garment IDs and contact are held in
// a separate negative range on the new playable mesh. Never address the crowd.
#if defined(TH_Avatar)
{
    float2 thX=ddx(Coord),thY=ddy(Coord);
    [branch] if(Key.y < -1.5)
    {
        float thId=floor(-Key.y+.011);
        float thAO=saturate((-Key.y-thId)*1.49925);
        float thGrain=0.;
        float thPolish=0.;
        float thTwill=0.;
        float thWool=0.;
        float thLeather=0.;
        float thKnit=0.;
        SpecPower=.293;
        Shine=.0;
        Emit=0.;
        Bump=float3(0.,0.,1.);
        Occlusion=1.-thAO*.746;
        float thDark=1.-thAO*.489;
        if(thId<5.||thId==24.||thId==28.)
        {
            // Muted neutral fawn cotton, deeper at the rolled lip and lining.
            col=float3(.341,.277,.181);
            col*=thId==3.?.838:(thId==4.?1.13:(thId==24.?.863:(thId==28.?.368:1.)));
            thTwill=1.;
        }
        else if(thId==5.||thId==6.||thId==9.||thId==26.||thId==29.)
        {
            thWool=float(thId==9.||thId==5.);
            thKnit=1.-thWool;
            col=(thId==9.)?float3(.043,.049,.056):(thId==6.?float3(.018,.027,.039):(thId==26.?float3(.071,.055,.041):float3(.019,.022,.026)));
        }
        else if(thId==8.||thId==11.||thId==12.||thId==25.||thId==27.)
        {
            col=thId==8.?float3(.041,.019,.011):thId==11.?float3(.036,.026,.021):thId==12.?float3(.009,.008,.007):thId==25.?float3(.023,.015,.009):float3(.087,.052,.036);
            thLeather=1.;
        }
        else if(thId==7.||thId==10.)
        {
            col=thId==10.?float3(.127,.094,.051):float3(.039,.021,.012);
            Micro=thId==10.?.316:.309;
            Shine=thId==10.?.562:.064;
            SpecPower=.444;
        }
        else
        {
            // Hair, skin and the wet line of the eyes. Keep the scan's dark brows.
            col=thId==13.?float3(.379,.226,.191):thId==14.?float3(.035,.020,.013):
                thId==15.?float3(.071,.042,.025):thId==16.?float3(.023,.012,.008):
                thId==17.?float3(.363,.133,.089):thId==18.?float3(.049,.068,.045):
                thId==19.?float3(.004,.003,.002):thId==20.?float3(.376,.358,.316):
                thId==21.?float3(.675,.734,.775):thId==22.?float3(.29,.079,.056):float3(.071,.019,.013);
            float thEye=float(thId>=18.&&thId<22.);
            Micro=lerp(.52,.159,thEye);
            SpecPower=lerp(.351,.497,thEye);
            if(thId==13.||thId==17.)Emit=col*.025;
            if(thId==21.)Emit=col*.184;
        }
        [branch] if(thLeather+thTwill+thWool+thKnit>.01)
        {
            float2 thQuad=float2(thLeather+thKnit,thLeather+thWool);
            float thFreq=thTwill*2.89+thWool*2.15+thKnit*2.86+thLeather*3.168;
            float2 thUV=.005+thQuad*.5+.49*frac(Coord*thFreq);
            float4 thCloth=ClothAR.SampleGrad(ClothARSampler,thUV,thX*.49*thFreq,thY*.49*thFreq);
            float4 thRel=ClothN.SampleGrad(ClothNSampler,thUV,thX*.49*thFreq,thY*.49*thFreq);
            float thMean=thTwill*.69+thWool*.46+thKnit*.68+thLeather*.196;
            thGrain=clamp(thRel.a-thMean,-.263,.319);
            col*=1.+thGrain*(1.33+thWool*.291+thLeather*.338);
            float thThread=.5+.5*cos(2481.*Coord.x+1741.*Coord.y);
            col*=1.+(thThread-.5)*.109*thTwill*(1.-smoothstep(.00034,.00147,max(length(thX),length(thY))));
            Micro=clamp(thCloth.a+.049-.301*thLeather+.064*thGrain,.247,.894);
            Bump=normalize(float3((thRel.rg-.5)*(.735+.28*thLeather),1.));
            SpecPower=.258+.19*thLeather;
            Occlusion*=lerp(.779,1.,thRel.b);
        }
        col*=thDark;
    }
    else
    {
        col*=float3(1.,.982,.969);
        Micro=clamp(Micro,.364,.641);
        SpecPower=.334;
    }
}
#endif

// Rolling stock. UVs follow the stamped panels, not world position.
// Only surfaces authored in fleet.py have this narrow signed interval.
#if defined(TH_Solid) || defined(TH_Glass)
{
    float2 carDx=ddx(Coord),carDy=ddy(Coord);
    [branch] if (Key.y < -41.96 && Key.y > -42.74)
    {
        float vAO=saturate((-42.-Key.y)*1.499);
        float vWet=1.-State.z;
        float4 vOrange=Grain.SampleGrad(GrainSampler,Coord*6.37,carDx*6.37,carDy*6.37);
        float4 vDirt=Grain.SampleGrad(GrainSampler,Coord*float2(.477,.742),carDx*float2(.477,.742),carDy*float2(.477,.742));
        float vFine=vOrange.r-.5;
        Occlusion=1.-.758*vAO;
        #if defined(TH_Solid)
            float3 vN=normalize(Outward);
            float vGrazing=pow(1.-saturate(abs(dot(vN,DriverEye))),4.);
            float vPaint=float(refId==54.||refId==56.||refId==61.||refId==96.||refId==164.||refId==212.||refId==380.);
            float vChrome=float(refId==226.||refId==344.);
            float vRubber=float(refId==311.||refId==36.||refId==33.);
            float vLamp=float(refId==169.||refId==354.||refId==327.);
            float vLeather=float(refId==195.||refId==409.);
            float vSill=(1.-smoothstep(.19,.821,-Coord.y))*(1.-saturate(abs(vN.z)*1.42));
            float vFilm=saturate(.111+.78*vDirt.g+.524*vFine)*vSill*(1.-.41*vWet);
            float vGlint=saturate(.41+.59*vN.z)*vGrazing;
            float vRed=float(refId==54.);
            float vWhite=float(refId==61.);
            col=lerp(col,bc.rgb*(1.+vFine*.076)*(1.-.33*vAO),saturate(vPaint+vRubber+vChrome+vLamp+vLeather));
            col=lerp(col,float3(.51,.014,.019)*(1.-.27*vAO),vRed);
            col=lerp(col,col*.824,vWhite);
            col+=float3(.029,.039,.046)*vGlint*vPaint;
            col=lerp(col,float3(.087,.069,.048),vFilm*.19*(vPaint+vChrome+vRubber));
            Shine=lerp(Shine,.344-.161*vWhite-.144*vRed,vPaint);
            Micro=lerp(Micro,clamp(.206-.065*vWet+.031*vFine+.264*vFilm+.108*vAO,.098,.614),vPaint);
            SpecPower=lerp(SpecPower,.584+.062*vWet,vPaint);
            Shine=lerp(Shine,.873,vChrome);
            Micro=lerp(Micro,.149+.058*vFine+.21*vFilm+.101*vAO,vChrome);
            Shine*=1.-saturate(vRubber+vLeather);
            Micro=lerp(Micro,.714+.068*vFine-.215*vWet,vRubber);
            Micro=lerp(Micro,.609+.096*vFine+.134*float(refId==409.),vLeather);
            SpecPower=lerp(SpecPower,.333,vRubber+vLeather);
            float vPrism=.882+.118*cos(Coord.x*760.)*cos(Coord.y*698.)*(1.-smoothstep(.001,.005,max(length(carDx),length(carDy))));
            col*=lerp(1.,vPrism,vLamp);
            Emit*=lerp(1.,vPrism*(.44+.63*State.w),vLamp);
            Micro=lerp(Micro,.128,vLamp);
            float vStrength=.006+.017*vPaint+.18*vRubber+.197*vLeather+.043*vFilm;
            Bump=normalize(float3((vOrange.ba-.5)*vStrength,1.));
        #else
            // Laminated safety glass, retained transmission at normal incidence.
            float vEdge=pow(1.-saturate(abs(dot(Eye,SurfaceN))),3.84);
            float vTint=saturate(.51+.43*SurfaceN.z);
            Alpha=clamp(.255+.61*vEdge+.056*vAO+.08*vWet,.22,.91);
            col=lerp(float3(.008,.019,.022),float3(.066,.107,.139),vTint*vEdge);
            Micro=clamp(.074+.043*vFine+.016*vDirt.g,.046,.153);
            Shine=.12;SpecPower=.584;
            Bump=normalize(float3((vOrange.ba-.5)*(.0021+.017*vWet),1.));
            Emit=0.;
        #endif
    }
}
#endif
