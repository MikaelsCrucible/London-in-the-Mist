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
