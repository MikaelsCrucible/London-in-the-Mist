// The six photographic skies and diffuse skylights share the same world orientation.
float3 ray=normalize(-Eye);
float3 light=TextureCubeSampleLevel(Cloud,CloudSampler,ray,0).rgb;
float band=1-smoothstep(.01,.27,ray.z);
float blue=1-step(.25,abs(State.y-4));
light*=lerp(float3(1,1,1),float3(.828,.991,1.013)*lerp(1,.453,band),blue);
light*=lerp(1,.923,band*(1-step(.25,abs(State.y-1))));
// Hold the chromatic horizon and modulate measured photographic structure only.
// No synthetic noise in the sky, and no weather change outside the walk.
float skyArea=saturate(Walk)*(1-step(.25,min(abs(State.y-1.),abs(State.y-6.))));
float luma=max(1e-4,dot(light,float3(.2126,.7152,.0722)));
float mids=lerp(.623,.851,band);
float highlight=1.+.21*clamp(log2(luma/mids),-.77,.83)*(1.-.87*band);
light*=lerp(1.,highlight*lerp(float3(.978,1.006,1.034),float3(1.056,1.035,1.008),band),skyArea);
return light*Response.y;
