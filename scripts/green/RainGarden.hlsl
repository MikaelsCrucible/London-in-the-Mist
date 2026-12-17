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
            // GREEN_MUSTER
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
            // GARDEN_SETTS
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
