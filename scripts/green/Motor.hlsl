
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
