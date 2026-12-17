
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
