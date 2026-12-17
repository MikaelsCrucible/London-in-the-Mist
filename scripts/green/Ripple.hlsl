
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
