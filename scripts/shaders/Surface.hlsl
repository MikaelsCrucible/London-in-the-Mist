// THAMES  - linear PBR. Key.x = (original material id + .5) / 512; Key.y = fabric weight.
// State = seconds, weather 1-6, dry fraction, strength of inhabited windows.
// Response = luminaire scale, sky radiance, local contrast, wind multiplier.
float2 loc = float2(Key.x,0);
float4 bc = Texture2DSampleLevel(Paint,PaintSampler,float2(loc.x,0.03125),0);
float4 ms = Texture2DSampleLevel(Paint,PaintSampler,float2(loc.x,0.09375),0);
float4 lum = Texture2DSampleLevel(Paint,PaintSampler,float2(loc.x,(State.y+4.5)*.0625),0);
float3 col = bc.rgb;
float3 p = MeterPos * .01;
float refId=floor(Key.x*512.);
Shine = ms.x;
Micro = max(bc.w,.045);
Alpha = saturate(ms.z);
Emit = lum.xyz * Response.x;
Bump = float3(0,0,1);
SpecPower = .5;
// Geometric hemispherical accessibility, carried independently of base colour.
// UE applies this mask to indirect lighting, so direct lights and moving shadows still react.
float cavity = saturate(-Key.y);
Occlusion = 1 - saturate(Response.z * cavity);
#if defined(TH_Fabric) || defined(TH_Crowd) || defined(TH_Avatar) || defined(TH_Bark)
    float4 tile = Texture2DSampleLevel(Paint,PaintSampler,float2(loc.x,0.15625),0);
    float idx = max(0,round(tile.x));
    float2 address = float2(fmod(idx,4),floor(idx*.25));
    float2 q = float2(Coord.x,Coord.y-1) * tile.y;
    // Source v is flipped so that increasing v walks down the bitmap.
    float2 texcoord = (address+.015625+frac(q)*.96875)*.25;
    float2 dx = ddx(q)*.2421875,dy=ddy(q)*.2421875;
    float4 bmp = Dyes.SampleGrad(DyesSampler,texcoord,dx,dy);
    float4 no = Relief.SampleGrad(ReliefSampler,texcoord,dx,dy);
    float2 dn = no.xy * 2-1;
    #if defined(TH_Crowd) || defined(TH_Avatar)
        float4 dye = Texture2DSampleLevel(Paint,PaintSampler,float2(loc.x,.21875),0);
        float luma = dot(bmp.rgb,float3(.2126,.7152,.0722));
        col=lerp(bmp.rgb,dye.rgb*luma,saturate(Key.y*dye.w))*lerp(.68,1,no.b);
        #if defined(TH_March)
        if(WalkerID>0.5 && Key.y>.0001)
        {
            // Normalise to the measured median of each of the six garments.
            // Screen derivatives of the scan are left intact, as are skin and accessories.
            float median=refId==80?.093:(refId==79?.054:(refId==91?.034:(refId==82?.011:(refId==83?.508:.553))));
            float weight=saturate(Key.y);
            float repeat=fmod(WalkerID,19.);
            float3 wool=repeat<1.?float3(.223,.154,.099):
                repeat<2.?float3(.071,.086,.108):repeat<3.?float3(.032,.039,.051):
                repeat<4.?float3(.123,.163,.183):repeat<5.?float3(.141,.057,.043):
                repeat<6.?float3(.132,.124,.094):repeat<7.?float3(.034,.049,.094):
                repeat<8.?float3(.304,.238,.168):repeat<9.?float3(.032,.084,.083):
                repeat<10.?float3(.381,.326,.259):repeat<11.?float3(.123,.032,.043):
                repeat<12.?float3(.184,.195,.22):repeat<13.?float3(.063,.088,.071):
                repeat<14.?float3(.084,.069,.061):repeat<15.?float3(.193,.134,.176):
                repeat<16.?float3(.024,.034,.04):repeat<17.?float3(.089,.118,.185):
                repeat<18.?float3(.37,.19,.048):float3(.054,.039,.048);
            float weave=clamp((luma+.001)/(median+.001),.082,2.71);
            float3 variant=wool*weave*(.811+.395*frac(WalkerID*.407946))*lerp(.68,1,no.b);
            col=lerp(col,variant,weight*(repeat==7.?0.24:.988));
        }
        // Service uniforms are attached to the three-dimensional scanned
        // garments and retain their normal map and original photographed folds.
        if (Key.y < -16.)
        {
            // UVs interpolated just below an integer must not wrap skin to a saturated apron.
            float groupId=floor(-Key.y+.1875);
            float garment = clamp(4.*(-Key.y-groupId),0.,2.);
            float staff = groupId-16.;
            float3 duck = staff==1?float3(.027,.059,.043):staff==6?float3(.193,.023,.019):
                staff==2?float3(.086,.059,.036):staff==8?float3(.038,.049,.059):
                staff==9?float3(.105,.067,.12):staff==12?float3(.023,.052,.072):float3(.13,.079,.047);
            float3 poplin = (staff==5||staff==12||staff==6)?float3(.594,.576,.546):
                (staff==1?float3(.102,.111,.1):float3(.089,.096,.102));
            float linen = clamp((luma+.013)/(staff==1?.489:staff==8||staff==6?.068:staff==2?.17:.243),.28,1.67);
            float3 fabric = lerp(poplin,duck,smoothstep(1.14,1.81,garment))*linen;
            col=lerp(col,fabric*lerp(.73,1.,no.b),smoothstep(.14,.82,garment));
            Occlusion=1.;
        }
        #endif
        Shine = no.a;
        Micro = max(.225,bmp.a);
        dn*=.88;
    #else
        float4 flags=Texture2DSampleLevel(Paint,PaintSampler,float2(loc.x,.28125),0);
        float2 ground=p.xy+float2(p.z*.41,p.z*.65);
        float4 weathering=Texture2DSample(Grain,GrainSampler,ground*.0121);
        float cloud=saturate(.5+(weathering.r-.5)*.84 + (weathering.g-.5)*.19);
        float streak = Texture2DSample(Grain,GrainSampler,float2(p.x+p.y,p.z*.125)*.048).x;
        float wet=saturate(tile.w * (1-State.z*.92)*Pigment.x);
        col=lerp(col,bmp.rgb,tile.z);
        col*=lerp(1,.53+.505*smoothstep(.19,.766,cloud),lerp(.64,.92,wet));
        col*=lerp(1,.741+.259*smoothstep(.211,.64,streak),flags.x);
        col*=lerp(float3(1,1,1),float3(.513,.548,.573),wet);
        col*=lerp(.64,1,no.z);
        float damp=.28+.68*smoothstep(.205,.719,cloud);
        float dark=1-smoothstep(.23,.433,cloud);
        Micro=lerp(.914*bmp.a,max(.099,bmp.a*damp),saturate(3*wet));
        Micro=lerp(Micro,.078,wet*dark*.85);
        Micro=max(.052,Micro);
        SpecPower=.47+wet*.195;
        Micro=lerp(Micro,max(.058,Micro*.734),wet);
        dn*=lerp(.72,.195,dark*wet);
        // Recesses under windows have less visible sky than their sill.
        float deep=smoothstep(.21,.87,cavity);
        col*=lerp(1,.845,deep);
        col*=lerp(1,Pigment.y,1-wet);
        #if defined(TH_Fabric)
        if(refId==6||refId==7)col*=float3(1.02,.933,.894);
        if(Key.y>875. && Key.y<885.)
        {
            // Granite kerb. Material coordinates are measured along a ring and
            // across its actual profile, including the 11 mm chamfer.
            float sideM=Coord.y;
            float rough=Grain.SampleGrad(GrainSampler,p.xy*.997,ddx(p.xy)*.997,ddy(p.xy)*.997).g;
            float runoff=Grain.SampleGrad(GrainSampler,p.xy*.162,ddx(p.xy)*.162,ddy(p.xy)*.162).r;
            float along=Coord.x/.9;
            float lineAA=max(.001,fwidth(Coord.x));
            float seam=(1.-smoothstep(.003,.006+lineAA,abs(frac(along+.5)-.5)*.9))*(1.-smoothstep(.01,.078,lineAA));
            float sel=frac(sin(floor(along)*17.31+2.11)*913.71);
            float border=1.-smoothstep(.006,.037+lineAA,abs(sideM-.301));
            if(refId==157.)
            {
                float grain=.799+.39*rough;
                float lum=dot(col,float3(.2126,.7152,.0722));
                col=float3(.239,.236,.233)*(.53+lum*.84)*grain*(.91+.18*sel)*(.71+.48*runoff);
                col*=lerp(.48,1.,smoothstep(-.127,-.057,sideM));
                col*=1.+.162*(1.-smoothstep(.002,.014,abs(sideM+.004)));
                col*=1.-seam*.671;
                Micro=clamp(Micro+.038-seam*.062,.106,.774);
                dn=dn*.341+float2(rough-.5,runoff-.5)*.081;
                Occlusion*=1.-.182*seam;
            }
            else if(refId==102.)
            {
                col*=lerp(.801,1.,saturate((sideM-.3)*.837));
                dn*=.79;
            }
            col*=1.-.276*border;
            Occlusion*=1.-.134*border;
        }
        #endif
    #endif
    Bump=normalize(float3(dn,sqrt(saturate(1-dot(dn,dn)))));
#elif defined(TH_Sash)
    // UV0 spans the opening. UV1 identifies the original pane and the
    // stable bay within its module. Positive metadata identifies separate room bays.
    // Intersect the refracted sight line with a room behind the physical
    // joinery. The wall, cornice, floor and objects have different depths.
    float roomNo=round(max(Key.y,0));
    // Reserve a block of exactly representable half integers for the
    // film insert. Existing street glass keeps the previous response.
    bool furnished=roomNo>=1536. && roomNo<=2031.;
    roomNo-=furnished?1536.:0.;
    float secondary=furnished?0.:step(99.5,roomNo);
    float storefront=furnished?0.:step(199.5,roomNo);
    float seed=frac(RoomSeed*11.92384+roomNo*.43832+refId*.061823);
    float4 rng=frac((seed.xxxx+.8176)*float4(11.531,4.437,7.157,8.213));
    rng=frac((rng+.048)*(rng.wxyz+1.861)*16.337);
    float3 axis=normalize(float3(Outward.xy,float(0.))+float3(.000001,.000001,0));
    float3 horizontal=float3(axis.y,-axis.x,0.);
    float incidence=saturate(abs(dot(Eye,axis)));
    float2 d=-float2(dot(Eye,horizontal),Eye.z)/max(incidence,.043)*float2(1.08,.861);
    float2 qs=saturate(Coord);
    float aa=clamp(max(fwidth(qs.x),fwidth(qs.y)),.00073,.16);
    float2 positive=step(float2(0,0),d);
    float2 limits=lerp(float2(-.609,-.403),float2(1.651,1.384),positive);
    float2 hitD=(limits-qs)/(d+lerp(-.00028,.00028,positive));
    float depth=1.471+rng.z*.963;
    float wallD=min(depth,min(hitD.x,hitD.y));
    float2 hitPoint=qs+d*wallD;
    float side=step(hitD.x,min(hitD.y,depth));
    float floorCeil=step(hitD.y,min(hitD.x,depth));
    float ceiling=step(.64,hitPoint.y)*floorCeil;
    float floorArea=floorCeil-ceiling;
    float along=lerp(hitPoint.x,wallD,side);
    float2 roomUV=float2(along,hitPoint.y);
    float3 plaster=lerp(float3(.462,.402,.304),float3(.32,.418,.471),rng.x);
    float3 room=plaster*(1-side*.221);
    room*=lerp(float3(1,1,1),float3(.25,.182,.124),1.-smoothstep(-.115,-.094,roomUV.y));
    float baseTrim=(1.-smoothstep(.009,.018+aa,abs(hitPoint.y+.1)));
    float highTrim=1-smoothstep(.017,.032+aa,abs(hitPoint.y-1.307));
    room=lerp(room,float3(.586,.527,.432),max(baseTrim,highTrim));
    room=lerp(room,float3(.16,.109,.084)*lerp(.8,1.13,step(.054,frac(hitPoint.x*4.71+.03))),floorArea);
    room=lerp(room,float3(.463,.427,.354)*(.87+.13*step(.057,frac(wallD*2.42))),ceiling);
    // A framed print, shelves at a second plane, books and a desk return.
    if (furnished)
    {
        // The picture rail casts a shadow on the plaster, the lower wall
        // is panelled in a second paint colour. Keep trims off the ceiling.
        float dado=1.-smoothstep(.297,.309+aa,roomUV.y);
        float rail=(1.-smoothstep(.005,.012+aa,abs(roomUV.y-.886)));
        float2 recessed=abs(frac(float2(roomUV.x*2.72,(roomUV.y+.09)*2.651))-.5);
        float beading=1.-smoothstep(.0025,.012+aa,abs(max(recessed.x,recessed.y)-.403));
        float3 moulding=lerp(room,(room*(.52+.32*rng.y)+float3(.025,.041,.039))*(1.+.56*beading),dado);
        moulding*=1.-.27*saturate(1.-abs(roomUV.y-.861)*39.);
        moulding=lerp(moulding,plaster*1.21,max(rail,1.-smoothstep(.006,.015+aa,abs(roomUV.y-.301))));
        room=lerp(moulding,room,floorCeil);
    }
    float2 art=abs(roomUV-float2(.399+rng.w*.321,.658));
    float frame=1.-smoothstep(.218,.236+aa,max(art.x*.814,art.y));
    float inside=1.-smoothstep(.194,.214+aa,max(art.x*.811,art.y));
    float3 picture=lerp(float3(.068,.043,.032),float3(.207,.222,.208)*(.44+.82*rng.z),inside);
    room=lerp(room,picture,frame*(1-floorCeil));
    float2 furniture=qs+d*(depth*.727);
    float2 box=abs(furniture-float2(.248+rng.x*.503,.024));
    float dresser=(1.-smoothstep(.463,.483+aa,box.x))*(1.-smoothstep(.241,.263+aa,box.y))*step(depth*.727,wallD);
    float shelves=step(.49,rng.w);
    dresser*=lerp(1.,smoothstep(.08,.24,rng.x),shelves);
    float runner=1.-smoothstep(.003,.013+aa,abs(furniture.y-.239));
    room=lerp(room,lerp(float3(.091,.049,.025),float3(.336,.171,.074),runner),dresser);
    float2 lib=qs+d*(depth*.905);
    float2 shelf=abs(lib-float2(1.07-rng.z*.73,.241));
    float shelfMask=(1.-smoothstep(.372,.39+aa,shelf.x))*(1.-smoothstep(.503,.53+aa,shelf.y))*step(depth*.905,wallD)*shelves*(1-dresser);
    float band=frac((lib.y+.019)*5.6);
    float spine=frac(lib.x*27.);
    float dye=frac(floor(lib.x*27.)*.731+floor(lib.y*5.6)*.432+seed);
    float3 books=lerp(float3(.174,.069,.048),float3(.109,.157,.148),dye);
    books=lerp(books,float3(.301,.226,.15),step(.89,dye));
    books*=.54+.46*smoothstep(.02,.154+aa*13,spine);
    room=lerp(room,lerp(float3(.124,.073,.041),books,step(.116,band)*step(band,.642+dye*.271)),shelfMask);
    float lampDepth=.683+rng.w*.42;
    float2 lightAt=qs+d*lampDepth;
    float2 bulb=lightAt-float2(.268+rng.x*.552,.826+rng.z*.16);
    float shade=1.-smoothstep(.049,.062+aa,max(abs(bulb.y),abs(bulb.x)*.358+bulb.y*.327));
    float cord=(1.-smoothstep(.002,.007+aa,abs(bulb.x)))*step(.015,bulb.y);
    room=lerp(room,float3(.044,.041,.036),cord*step(lampDepth,wallD));
    float lamp=shade*step(lampDepth,wallD);
    room=lerp(room,float3(.91,.751,.502),lamp);
    // Facing drapes and drawn blinds move independently in perspective.
    float2 cloth=qs+d*(.07+.12*rng.z);
    float seam=.053+.148*rng.x+.017*sin(cloth.y*5.+seed*5.);
    float gathers=1.-smoothstep(seam,seam+.028+aa,min(cloth.x,1-cloth.x));
    float curtain=furnished?0.:gathers*step(.34,rng.w)*(1.-storefront);
    float folds=.762+.187*cos(cloth.x*115.+rng.w*6.)+.072*sin(cloth.x*38.);
    float3 gauze=lerp(float3(.277,.188,.132),float3(.572,.534,.456),rng.z)*folds;
    room=lerp(room,gauze,curtain);
    float shutter=furnished?0.:max((refId==167)?1.:0.,step(.764,rng.y)*(1.-storefront));
    float2 slat=qs+d*.038;
    float shadeLimit=.206+.615*rng.w;
    float open=smoothstep(shadeLimit-.009,shadeLimit+.014+aa,slat.y);
    float tilt=.62+.26*sin(137.8*slat.y)*saturate(1.-aa*27.);
    room=lerp(room,tilt*float3(.287,.296,.265),open*shutter);
    float edge=saturate(min(min(qs.x,qs.y),min(1.-qs.x,1.-qs.y))*29.);
    float sizeFade=1.-smoothstep(.027,.117,aa);
    float lit=(refId==202||refId==118||refId==124)?1.:0.;
    float occ=step(lerp(.942,.814,secondary)+State.z*.034,rng.x);
    if(furnished) occ=step(.749+State.z*.084,rng.x);
    occ*=smoothstep(.172,.893,State.w)*(1.-lit);
    occ=lerp(occ,max(occ,.16*step(.45,rng.y)),storefront);
    float3 cabinColour=lerp(float3(1.,.562,.251),float3(.704,.81,.986),step(.854,rng.y));
    float3 interior=room*lerp(.284,.663,lit);
    float3 reflected=lerp(col,float3(.026,.046,.061),.29);
    col=lerp(reflected,interior,lerp(.15,.526,sizeFade)*(.51+.49*incidence));
    col*=.683+.317*edge;
    float3 baseLight=Emit+occ*cabinColour*Response.x*.234;
    float3 cascade=baseLight*lerp(1.,.288+room*1.952,sizeFade)*(.552+.448*edge);
    Emit=cascade*(.535+.465*incidence)+cabinColour*(lamp*sizeFade)*(lit+occ)*Response.x*(.34+.612*State.w);
    // Give a window without an electric light a view of the cool street
    // daylight. Soft indirect bounce varies with a blind or a drawn curtain.
    float exteriorDay=1.-smoothstep(.494,1.08,State.w);
    float returnDay=(.018+.054*rng.z)*exteriorDay+.0022;
    if (furnished)
    {
        returnDay=(.035+.093*rng.z)*exteriorDay+.0027;
        float3 glow=float3(1.,.617,.283)*exp2(-dot(bulb,bulb)*26.);
        Emit+=glow*occ*sizeFade*edge*Response.x*.214*step(lampDepth,wallD);
    }
    float3 bounced=room*float3(.626,.767,.974)*returnDay*(.451+.549*incidence);
    Emit+=bounced*Response.y*edge*sizeFade*(1.-saturate(lit+occ));
    Micro=furnished?.063+.062*rng.z:.091+.059*rng.z;
    Shine=.156;
    SpecPower=.542*Glazing.y;
    float2 warp=Texture2DSample(Grain,GrainSampler,p.xy*.072+p.zz*float2(.026,.084)).ba-.5;
    Bump=normalize(float3(warp*(.009+.015*(1.-State.z)),1.));
#elif defined(TH_Tide)
    // Flowing gradients, in projected survey metres. A grazing view should
    // keep a band of short reflected waves rather than mip to a flat normal.
    float t = State.x+.04166667;
    float2 xy=p.yx;
    float2 place=(xy+float2(352,960))/float2(768,1536);
    float2 edge=min(place,1-place);
    float4 shelter=Texture2DSample(Reach,ReachSampler,saturate(place))*saturate(46*min(edge.x,edge.y));
    float2 along=xy-float2(.1603,.517)*t;
    float4 patches=Texture2DSample(Grain,GrainSampler,along*float2(.008,.012));
    float footprint=max(.0001,min(length(ddx(xy)),length(ddy(xy))));
    float lod=clamp(log2(footprint*26)-.63,0,5);
    float4 swell=Texture2DSampleLevel(Grain,GrainSampler,along*float2(.018,.026),lod);
    float4 crests=Texture2DSampleLevel(Grain,GrainSampler,(xy-float2(.08015,.28)*t)*float2(.054,.078),lod+.41);
    float4 cap=Texture2DSampleLevel(Grain,GrainSampler,(xy-float2(.0534,.231)*t)*float2(.143,.207),lod+1.03);
    float4 small=Texture2DSampleLevel(Grain,GrainSampler,(xy-float2(.0401,.118)*t)*float2(.552,.783),lod+1.84);
    float4 flow=Texture2DSample(Grain,GrainSampler,(xy.yx-t*float2(.191,.076))*float2(.031,.035));
    float wind=lerp(.707,1.14,smoothstep(.16,.77,patches.r));
    float2 chop=(swell.ab-.5)*.173+(crests.ab-.5)*.123+(cap.ab-.5)*.087+(small.ab-.5)*.045+(flow.ba-.5)*.036;
    // In UE, X points north. Alpha is the steep gradient across the crests.
    chop*=float2(1.19,.729)*wind*Flow.x*lerp(1,.665,shelter.g);
    float twist=sin(xy.x*.24+xy.y*.135)*.42;
    float3 phi=float3(dot(xy,float2(.378143,.925747))-1.334*t,dot(xy,float2(.803288,-.59559))-.66*t,dot(xy,float2(-.46373,.885984))-.873*t)*float3(.37445,.75456,.93598)+twist;
    float3 slopes=cos(phi)*float3(.01760,.02037,.01966);
    chop-=float2(dot(slopes,float3(.926,-.596,.886)),dot(slopes,float3(.378,.803,-.464)))*Flow.y;
    Bump=normalize(float3(chop,1));
    float silt=smoothstep(.149,.84,patches.r);
    col=lerp(float3(.042,.038,.028),float3(.101,.084,.056),silt);
    float shade=saturate(.83*shelter.r+.78*shelter.g+.244*shelter.b+.28*shelter.a);
    float dusk=1-step(.26,abs(State.y-4));
    float under=lerp(1,.754,dusk);
    SpecPower=.292*Flow.w*lerp(1,.328,shade)*under;
    col*=Flow.w*lerp(.846,.356,shade)*under;
    Occlusion=lerp(.94,.125,shade);
    Micro=clamp(Flow.z*(.068+.057*silt+.012*(crests.r-.5))+.037*shade,.041,.184);
    // Project the real lampposts into the local microfacet distribution.
    // In the lookup only the light positions and geometrical access are
    // stored. No radiance is baked into the colour, reflection or shadow.
    // UE stores north before east. The harbour grid is in Blender metres.
    [branch] if(Spark.x>.001 && Eye.z>0.001 && min(edge.x,edge.y)>0.)
    {
        float2 heading=-Eye.yx*rsqrt(max(.000001,dot(Eye.xy,Eye.xy)));
        float bearing=floor(64*frac(atan2(heading.y,heading.x)*.15915494309+.0078125));
        float2 page=float2(fmod(bearing,8)*256,floor(bearing*.125)*96);
        float2 site=place*float2(64,96)-.5;
        float2 blend=frac(site);
        float2 slope=chop.yx*float2(.872,.913);
        float2 crestSlope=float2(dot(heading,slope),dot(float2(-heading.y,heading.x),slope));
        float energy=0;
        [unroll] for(int sampleSite=0;sampleSite<4;++sampleSite)
        {
            float2 side=float2(sampleSite&1,sampleSite>>1);
            float2 corner=clamp(floor(site)+side,0.,float2(63,95));
            float2 weight=lerp(1.-blend,blend,side);
            float2 cell=corner*float2(12,16)-float2(346,952);
            float2 entry=page+corner*float2(4,1);
            float response=0;
            [unroll] for(int k=0;k<4;k++)
            {
                float4 lamp=Texture2DSampleLevel(Lights,LightsSampler,(entry+float2(k+.5,.5))/float2(2048,768),0);
                float3 delta=float3(lamp.xy+(cell-xy),lamp.z-p.z);
                float inv=rsqrt(max(.1,dot(delta,delta)));
                float3 L=delta*inv;
                float3 H=L+Eye.yxz;
                float2 tilt=float2(dot(H.xy,heading),dot(H.xy,float2(-heading.y,heading.x)))/max(.005,H.z);
                float2 sigma=float2(.064,.033)*Spark.y+float2(.032,.045)*silt;
                float2 q=(tilt-crestSlope)/sigma;
                float2 broad=tilt/(sigma*1.69);
                float lobe=exp2(-1.18*dot(q,q))+.086*exp2(-dot(broad,broad));
                float fade=saturate(1.-.00169/max(.0005,inv));
                response+=lamp.w*lobe*(.31+.86*saturate(inv*95.))*fade;
            }
            energy+=response*weight.x*weight.y;
        }
        float scatter=.645+.58*crests.r+.19*small.g;
        Emit+=float3(1,.622,.288)*energy*scatter*Spark.x*lerp(1,.29,shade)
               *saturate(43*min(edge.x,edge.y))*saturate((.77-Eye.z)*4.);
    }
#elif defined(TH_Froth)
    float4 crest=Texture2DSample(Grain,GrainSampler,p.xy*.245+State.x*float2(-.013,.009));
    Alpha=.69*smoothstep(.15,.89,crest.g);
    col*=1.41;
    Micro=.316;
    Bump=normalize(float3((crest.ba-.5)*.185,1));
    if(Key.y>143.5 && Key.y<148.)
    {
        float2 uvRill=float2(.875*p.x+.23*p.y+.28*p.z,p.z-.28*p.x+.14*p.y);
        float4 lobe=Texture2DSample(Grain,GrainSampler,uvRill*1.761+float2(-.041,-1.13)*State.x);
        float4 salt=Texture2DSample(Grain,GrainSampler,p.xy*.96+float2(-.15,.14)*State.x);
        float rim=1.-saturate(abs(dot(Eye,SurfaceN)));
        float fi=rim*rim;
        if(Key.y>146.)
        {
            float2 v=float2(dot(p.xy-float2(258.46,262.75),float2(-.83922,-.54379)),dot(p.xy-float2(258.46,262.75),float2(-.54379,.83922)));
            float2 rel=v-float2(.83,.63)*floor(v/float2(.83,.63)+.5);
            float radius=length(rel);
            float ring=cos(radius*97.15-21.*State.x)*(1.-smoothstep(.09,.312,radius));
            float2 wn=(salt.ba-.5)*.035+rel*ring*.046+(.5-crest.ba)*.012;
            Bump=normalize(float3(wn,1.));
            col=float3(.055,.076,.091)*(.78+.36*salt.g);
            Alpha=saturate(.22+.41*fi+.069*salt.g);
            SpecPower=.477;
            Shine=.107;
            Micro=.059+.074*salt.x;
        }
        else
        {
            // Colour and attenuation change continuously across the stream.
            float air=smoothstep(.255,.775,lobe.g*.613+salt.r*.387);
            col=lerp(float3(.19,.295,.362),float3(.811,.9,.94),air);
            Alpha=saturate(.24+.338*air+.294*fi);
            SpecPower=.482;
            Micro=.086+.152*air;
            Shine=.07;
            Bump=normalize(float3((lobe.ba-.5)*.381+(salt.ba-.5)*.19,1.));
            Emit+=float3(.009,.011,.012)*air;
        }
    }
#elif defined(TH_Horizon)
    float2 window=float2(Coord.x,1-Coord.y)*float2(.373,.315);
    float2 edge=abs(frac(window)-float2(.5,.48));
    float2 mask=saturate((float2(.297,.331)-edge)/max(fwidth(window),.002)+.5);
    float pane=mask.x*mask.y;
    float rnd=frac(52.982*.997*frac(dot(floor(window),float2(.06711056,.00583715))));
    float lit=step(.924,rnd)*pane;
    col=lerp(col,lerp(float3(.007,.014,.025),float3(.124,.162,.182),rnd*rnd),pane);
    Emit=lit*float3(1,.535,.238)*State.w*.786*Response.x;
    Micro=lerp(.53,.183,pane);
    Shine=lerp(.17,.46,pane);
#elif defined(TH_Glass) || defined(TH_Pool) || defined(TH_Dew)
    float2 pane=p.xy+float2(.37*p.z,p.z*.89);
    float4 flakes=Texture2DSample(Grain,GrainSampler,pane*.031);
    float fres=pow(1-saturate(abs(dot(Eye,SurfaceN))),4.6);
    #if defined(TH_Pool)
        Alpha=saturate((.24+.71*fres)*saturate((.95-State.z)*1.71));
        SpecPower=.34;
        col=float3(.051,.062,.071);
        Micro=.048+.057*flakes.g;
        Shine=.065;
        float2 n=(flakes.ba-.5)*.015;
    #else
        Alpha=saturate(ms.z+.64*fres);
        col=col*float3(.681,.793,.872);
        Micro=clamp(Micro+(.5-flakes.x)*.075,.043,.353);
        float2 n=(flakes.ba-.5)*.012;
        SpecPower=.577;
        if(refId==391)
        {
            // London Eye laminated shell. Transparent back faces also filter
            // the scene seen from within the capsule.
            Alpha=saturate((.368+.29*fres)*Glazing.x);
            col=float3(.018,.048,.057);
            Shine=.124;
            SpecPower=.273;
            Micro=.091;
        }
        else if(refId==257||refId==111||refId==506)
        {
            Alpha=saturate((.112+.427*fres)*Glazing.y);
            col*=float3(.286,.248,.216);
            Shine=.104;
            SpecPower=.494;
            Micro=.065+.038*flakes.g;
            #if defined(TH_Glass)
            bool ceramic = refId==506;
            if(ceramic)
            {
                // The curtain is a real second skin. UVs are in surveyed metres.
                // Fade the fine ceramic screen into its mean as the period
                // approaches a pixel, leaving only the wider vertical pattern.
                float2 fp = float2(Coord.x,1.-Coord.y);
                float2 aa = max(fwidth(fp),.00001);
                float2 st = fp*float2(64.,61.);
                float2 pitch = abs(frac(st)-.5);
                float dots = 1.-smoothstep(.328,.421,length(pitch));
                float coverage = lerp(.441,dots,1.-smoothstep(.0011,.0088,max(aa.x,aa.y)));
                float strand = fp.x+.047*sin(3.82*fp.x+.81*fp.y)+.023*sin(fp.x*2.57-fp.y);
                float ripple = sin(strand*17.81)*.068+sin(strand*6.65+.337*fp.y)*.087;
                float lace = .5+.5*cos(5.27*strand+.113*sin(fp.y*4.77));
                float density = saturate(.493+.231*lace+ripple);
                float enamel = .21+density*.302+.524*coverage;
                Alpha = saturate((enamel+.14*fres)*Glazing.y);
                col = lerp(float3(.33,.398,.431),float3(.666,.718,.701),density*.45+coverage*.55);
                Micro = .109+.083*coverage;
                Shine=.167;
                SpecPower=.673;
                // Warm spill on the frit from the concealed luminaires.
                Emit += Response.x*State.w*float3(.084,.032,.016)*enamel;
                n*=.41;
            }
            // Project the live opposite pavement from the eye reflected
            // through the closest principal shop plane. This is only the
            // reflected component. The actual cabinets are behind the pane.
            if(PaneAxis.w>.001 && (refId==257||ceramic))
            {
                float2 pn=PaneAxis.xy;
                float2 pr=float2(-pn.y,pn.x);
                float3 diff=p-PanePoint.xyz;
                float normalError=abs(dot(diff.xy,pn));
                float alignment=abs(dot(pn,SurfaceN.xy));
                float sameWall=smoothstep(.962,.9997,alignment)*(1.-smoothstep(.287,.963,normalError));
                sameWall*=1.-smoothstep(PanePoint.w+.12,PanePoint.w+2.06,abs(dot(diff.xy,pr)));
                sameWall*=ceramic ? (1.-smoothstep(9.4,16.,abs(diff.z))) : (1.-smoothstep(2.04,3.14,abs(diff.z)));
                float3 reflected=reflect(-Eye,normalize(SurfaceN));
                float fwd=dot(reflected.xy,pn);
                float2 where=float2(dot(reflected.xy,pr),-reflected.z)/max(fwd,.128);
                where+=float2(flakes.z-.5,flakes.g-.5)*.0034;
                float2 st=where*PaneAxis.z+.5;
                float screen=saturate(min(1.-max(st.x,st.y),min(st.x,st.y))*18.)*smoothstep(.073,.329,fwd);
                float3 live=Texture2DSampleLevel(Reversed,ReversedSampler,saturate(st),0.).rgb;
                float gain=PaneAxis.w*sameWall*screen;
                float glazingFres=.124+.477*pow(1.-abs(dot(Eye,normalize(SurfaceN))),3.65);
                float3 radiance=max(0.,min(live,float3(9,8,8)));
                Alpha=max(Alpha,min(.837,.137+glazingFres*.63)*saturate(gain));
                Emit+=gain*glazingFres*radiance/max(.061,Alpha);
            }
            #endif
        }
    #endif
    Bump=normalize(float3(n,1));
#elif defined(TH_Leaf)
    float4 rust=Texture2DSample(Grain,GrainSampler,(p.xy+p.zz*.68)*.062);
    col*=lerp(float3(.42,.54,.47),float3(1.56,1.12,.915),rust.g);
    Micro=.413+.184*rust.g;
    SpecPower=.347;
#elif defined(TH_Rain)
    Alpha=(1-step(.25,abs(State.y-5)))*.38;
    col=float3(.106,.16,.23);
    Emit=col*.48;
#elif defined(TH_Proxy)
    col*=.829;
    SpecPower = .387;
    Occlusion*=.875;
    Micro=max(Micro,.165);
#else
    float2 uv=(p.xy+float2(p.z*.312,p.z*.731));
    float4 large=Texture2DSample(Grain,GrainSampler,uv*.0107);
    float4 fine=Texture2DSample(Grain,GrainSampler,uv*.135);
    float oxide=saturate(1-abs(ms.w-1));
    float reflected=saturate(ms.w-1);
    float patina=oxide*(1-smoothstep(.074,.268,fine.g));
    col*=1+((large.x-.6)*.248+(fine.g-.5)*.098)*lerp(.64,1.13,oxide);
    col=lerp(col,lerp(float3(.097,.071,.054),float3(.172,.081,.056),Shine),patina*.45);
    Micro=max(.039,Micro*(1+.269*(.48-fine.g))+patina*.09-ms.y*.045);
    float2 marks=(fine.ba-.5)*(.009+.049*oxide)+(large.ba-.5)*.044*reflected;
    Bump=normalize(float3(marks,1));
    SpecPower=.50+.19*ms.y;
#endif
#if defined(TH_Crowd) || defined(TH_Solid)
    // Interior of the wheel. Derive the revolving capsule band from its axis
    // and metre radius, so this occlusion moves with the seats at every phase.
    float3 v=p-float3(-57.3100,102.332,73.6);
    float axial=dot(v.xy,float2(-.10212166,.9947719));
    float across=dot(v.xy,float2(.9947719,.10212166));
    float radial=abs(length(float2(across,v.z))-65.405);
    float cabin=(1-smoothstep(1.94,2.33,radial))*(1-smoothstep(4.06,4.43,abs(axial)));
    cabin=saturate(cabin*Glazing.x);
    #if defined(TH_Crowd)
        col*=lerp(1,.518,cabin);
        Occlusion*=lerp(1,.46,cabin);
    #else
        float cabinInterior=refId==227||refId==261||refId==226||refId==69||refId==344||refId==177;
        col*=lerp(1,.483,cabin*cabinInterior);
        Occlusion*=lerp(1,.382,cabin*cabinInterior);
        if(refId==55||refId==384||refId==232)
        {
            // Mahogany finish and brass inlays. The gilt is separate geometry.
            col*=Glazing.z*(refId==232?float3(1.31,1.19,.83):float3(.72,.60,.533));
            Micro=refId==232?.221:.286;
            Shine=refId==232?.713:.211;
            SpecPower*=.81;
        }
        if(refId==232)col*=float3(1.21,1.02,.613);
        if(refId==58)Emit*=float3(1.126,1.226,1.245);
        col*=1-saturate(cavity*Glazing.w)*.18;
    #endif
#endif
#if defined(TH_Solid) || defined(TH_Fabric) || defined(TH_Crowd) || defined(TH_Avatar) || defined(TH_Sash)
    // The four layers hold sky obstruction alone. Sample the air outside
    // this face, interpolate up the storeys and fade past roof height.
    // All local lamps, direct sun and dynamic shadows stay separate.
    float3 air=p+Outward*.946;
    float2 courtUV=(air.yx+float2(2240,2520))/4480.;
    float2 marginUV=min(courtUV,1-courtUV);
    float4 canopy=Texture2DSample(Court,CourtSampler,saturate(courtUV));
    float zSky=max(air.z,p.z+.31);
    // Reject samples below elevated paving (under bridge, quay or terrace).
    canopy.r=min(canopy.r,canopy.g+.126);
    float skyBlock=lerp(canopy.r,canopy.g,saturate((zSky-5.51)/1.87));
    skyBlock=lerp(skyBlock,canopy.b,saturate((zSky-7.38)/3.67));
    skyBlock=lerp(skyBlock,canopy.a,saturate((zSky-11.05)/8.75));
    skyBlock*=saturate(54*min(marginUV.x,marginUV.y))*(1-smoothstep(18.3,32.4,zSky));
    float enclosure=smoothstep(.39,.938,skyBlock);
    float passage=smoothstep(.735,.984,skyBlock);
    #if defined(TH_Sash)
    float horizon=saturate(.067-Eye.z*1.923);
    float skyFres=.29+.71*pow(1.-incidence,3.31);
    Emit+=float3(.112,.154,.182)*skyFres*horizon*(1.-skyBlock*.82)*(.04+.96*exteriorDay)*Response.y*edge;
    #endif
    float shadeWeight=min(.92,Pigment.z*enclosure*.748);
    Occlusion*=1-shadeWeight;
    // Diffuse light in enclosed passageways is warmer with shop lights on.
    float entry=saturate(Pigment.w*passage*(.72+State.w*.235));
    col*=1-float3(.054,.195,.327)*entry;
    SpecPower*=1-.433*shadeWeight;
#endif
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
// @Architecture
SpecPower*=lerp(.52,1,Occlusion);
return saturate(col);
