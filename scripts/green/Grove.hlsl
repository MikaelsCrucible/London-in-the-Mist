// Survey datum in metres. Green foliage has explicit local sockets in addition
// to the geographic shader weight, and preserves the autumn leaf pool outside.
#if defined(TH_Leaf) || defined(TH_Bark)
    const float2 lnUV=(p.yx+float2(2240.,2520.))*(1./4480.);
    float lnArea=Texture2DSampleLevel(Frontage,FrontageSampler,saturate(lnUV),0).b;
    float4 lnSoil=Texture2DSampleLevel(GroundPlan,GroundPlanSampler,saturate((p.yx+640.)/1024.),0);
    #if defined(TH_Leaf)
    // New blades carry natural coordinate pairs and sun exposure in UV1.y.
    float lnNew=step(100.,Key.y);
    float lnParkID=(Key.y>101.99&&Key.y<107.)?floor(Key.y)-101.:((Key.y>70.5&&Key.y<75.5)?round(Key.y)-70.:0.);
    float lnTip=lerp(.183+.31*rust.g,saturate(Key.y-101.-lnParkID),lnNew);
    float lnAmber=(float(refId==229.)*.52+float(refId==156.)*.71+float(refId==381.)*.42)*(1.-lnNew);
    float lnMaturity=lerp(.48,1.,lnNew);
    float3 lnChrom=lerp(float3(.027,.078,.015),float3(.206,.291,.049),pow(lnTip,1.24));
    lnChrom=lerp(lnChrom,float3(.311,.197,.038),lnAmber);
    float lnStem=abs(Coord.x);
    float lnCross=abs(frac((Coord.y-lnStem*.705)*4.53+.4)-.5);
    float lnSmall=1.-smoothstep(.016,.105,max(fwidth(Coord.x),fwidth(Coord.y)));
    float lnVein=(.245*(1.-smoothstep(.003,.019,lnStem))+.167*(1.-smoothstep(.002,.055,lnCross)))*lnNew*lnSmall;
    lnChrom*=(.834+rust.y*.477+lnVein)*float3(1.012,1.055,1.13);
    float lnLive=max(lnArea,lnNew);
    // Lime foliage transmits more amber-green. Oak flushes in a blue-green,
    // distinct from the broad plane leaves over the river promenade.
    float3 lnTint=float3(1.,1.,1.);
    if(lnParkID==1.) lnTint=float3(.822,.954,.899);
    if(lnParkID==2.) lnTint=float3(1.124,1.097,.808);
    if(lnParkID==3.) lnTint=float3(.831,.895,1.177);
    if(lnParkID==4.) lnTint=float3(1.152,.982,.914);
    if(lnParkID==5.) lnTint=float3(.894,.841,.804);
    lnChrom*=lnTint;
    float lnShade=1.-.73*float(refId==51.);
    lnChrom=lerp(col,lnChrom,lnShade);
    col=lerp(col,lnChrom,lnLive);
    // Modest skylight transmission through thin blades. It follows the weather;
    // no luminous foliage or green glow at night.
    Emit+=lnChrom*lnLive*lerp(.027,.005,smoothstep(.4,.93,State.w))*lnMaturity;
    Micro=lerp(Micro,.414+.139*rust.x,lnLive);
    SpecPower=lerp(SpecPower,.296,lnLive);
    // Sward near the camera and small windfall leaves, in the same light as the lawn.
    [branch] if(Key.y>124.){
        float lnBlade=saturate(Coord.y);
        float lnCut=frac(Key.y);
        float3 lnGrass=lerp(float3(.088,.111,.029),float3(.241,.287,.104),lnCut);
        float3 lnLeaf=lerp(float3(.102,.054,.017),float3(.264,.179,.063),lnCut);
        float lnFall=step(126.8,Key.y);
        float lnRib=1.-smoothstep(.051,.186,lnStem);
        col=lerp(lnGrass,lnLeaf,lnFall)*(1.-.34*lnSoil.a)*(1.-.136*Pond.x);
        col*=(.707+.485*lnBlade+lnRib*.089+.138*(rust.y-.51));
        // Keep the artist-supplied upward-biased blade normals when the thin surface turns away.
        Bump=float3(0.,0.,Parameters.TwoSidedSign);
        Occlusion=lerp(.838,.998,lnBlade);
        Emit=col*(.213+.147*lnBlade)*(1.-.929*smoothstep(.4,.89,State.w))*(1.-lnFall*.617);
        Micro=.655-.267*Pond.x;
        SpecPower=.244;
    }
    #else
    // Exfoliating plane bark. Large islands, then chips and damp darkening at
    // the roots. Keep the authored scan, normal map and exposed pruning scars.
    float2 lnChart=(float2(p.x-p.y*.372+p.z*.19,p.z*1.16+p.y*.6))*.079;
    float4 lnKnots=Texture2DSample(Grain,GrainSampler,lnChart);
    float4 lnChips=Texture2DSample(Grain,GrainSampler,lnChart*3.716);
    float lnTone=lnKnots.g+.24*(lnChips.x-.5);
    float lnOld=smoothstep(.317,.358,lnTone);
    float lnYoung=smoothstep(.577,.636,lnTone);
    float3 lnPatch=lerp(float3(.104,.094,.077),float3(.24,.225,.164),lnOld);
    lnPatch=lerp(lnPatch,float3(.379,.346,.264),lnYoung);
    float lnBreak=1.-smoothstep(.014,.029,min(abs(lnTone-.32),abs(lnTone-.599)));
    float lnBase=Texture2DSampleLevel(Frontage,FrontageSampler,saturate(lnUV),0).r*40.-4.;
    float lnDry=smoothstep(.019,1.79,p.z-lnBase);
    lnPatch*=(.69+lnChips.r*.534)*(.65+.35*lnDry);
    // Scan charts on two vertical planes, with smooth weights on leaning trunks.
    float2 lnFlow=float2(.081*p.z+.033*sin(.855*p.z),0.);
    float2 lnA=(float2(p.y,-p.z)+lnFlow)*.789;
    float2 lnB=(float2(-p.x,-p.z)+lnFlow)*.789+.373;
    float2 lnVa=.505+.49*frac(lnA);
    float2 lnVb=.505+.49*frac(lnB);
    float lnMask=smoothstep(.32,.858,abs(normalize(cross(ddx(p),ddy(p))+float3(0.,0.,1.e-14)).x));
    float4 lnAl=lerp(SwardAR.SampleGrad(SwardARSampler,lnVb,ddx(lnB)*.49,ddy(lnB)*.49),
        SwardAR.SampleGrad(SwardARSampler,lnVa,ddx(lnA)*.49,ddy(lnA)*.49),lnMask);
    float4 lnRel=lerp(SwardN.SampleGrad(SwardNSampler,lnVb,ddx(lnB)*.49,ddy(lnB)*.49),
        SwardN.SampleGrad(SwardNSampler,lnVa,ddx(lnA)*.49,ddy(lnA)*.49),lnMask);
    lnPatch=lerp(lnPatch,lnAl.rgb*float3(1.082,1.134,1.08)*(.795+.205*lnDry),.636);
    lnPatch*=1.+.226*lnYoung-.09*(1.-lnOld);
    lnPatch*=1.-(.109+.18*(1.-lnDry))*Pond.x;
    // Smooth beech, fluted hornbeam and dark fissured oak bark. Only for
    // trees with registered Jubilee Gardens growth profiles, no other zone.
    [branch] if(Key.y>70.5&&Key.y<75.5){
        float lnKind=round(Key.y)-70.;
        float lnFurrow=saturate(.81*float(lnKind==3.)+.57*float(lnKind==2.)+.47*float(lnKind==4.)+.16*float(lnKind==1.));
        float lnFlute=sin(dot(p.yx,float2(29.37,31.75))+.562*p.z+lnKnots.b*4.27+lnChips.g*.937);
        float lnMortar=smoothstep(-.951,-.533,lnFlute+.207*lnChips.r);
        float3 lnGrey=lerp(float3(.148,.152,.135),float3(.179,.175,.152),lnKnots.r);
        float3 lnBrown=float3(.104,.080,.055)*(.74+.53*lnChips.g);
        lnPatch=lerp(lnGrey,lnBrown,lnFurrow)*(.855+.258*lnKnots.g);
        lnPatch*=.692+.366*lnDry-.166*Pond.x;
        lnPatch*=1.-(1.-lnMortar)*(.135+.42*lnFurrow);
        lnBreak=lerp(.038,(1.-lnMortar)*.769,lnFurrow);
        lnRel.rg=lerp(float2(.5,.5),lnRel.rg,.46+.52*lnFurrow);
    }
    float lnGain=.749*lnArea;
    col=lerp(col,lnPatch,lnGain)*(1.-.238*lnArea*lnBreak);
    Micro=lerp(Micro,.581+lnChips.y*.151,lnArea*.761);
    Bump=normalize(Bump+lnArea*float3(lnChips.rg-.5,0.)*(.091+.181*lnBreak)+float3(lnRel.rg-.5,0.)*lnArea*.628);
    #endif
#endif
